#!/usr/bin/env uv run --script
# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "kubernetes",
#     "pyyaml",
# ]
# ///
import base64
import subprocess
import sys

import yaml
from kubernetes import client, config
from kubernetes.client.rest import ApiException


def get_env_vars_from_pod_spec(pod_spec_yaml: str, namespace: str) -> list:
    """Parse a Kubernetes Pod spec YAML, extracts environment variables for the
    first container, and resolves secretKeyRef values using the Kubernetes API.

    Args:
        pod_spec_yaml: A string containing the Kubernetes Pod spec YAML.
        namespace: The Kubernetes namespace where the Pod (and secrets) exist.

    Returns:
        A list of dictionaries, where each dictionary represents an environment
        variable with 'name' and 'value'. 'value' will be None if a secret
        cannot be resolved and is not optional.
    """
    resolved_env_vars = []

    try:
        # Load Kubernetes config (already done in main, but good for standalone)
        # In this specific setup, the v1 API object is passed directly,
        # so config loading is handled once at the start of the script.
        # But this function could be called independently.
        pass # config loading is handled by the caller

        # Parse the Pod spec YAML
        pod_spec = yaml.safe_load(pod_spec_yaml)

        # Kubernetes API objects have 'kind' and 'apiVersion'. We are expecting a Pod.
        if pod_spec.get('kind') != 'Pod':
            print(f"Error: Provided YAML is not a Pod (kind: {pod_spec.get('kind')}).")
            return []

        if not pod_spec or 'spec' not in pod_spec or 'containers' not in pod_spec['spec']:
            print("Error: Invalid Pod spec: missing 'spec' or 'containers' section.")
            return []

        if not pod_spec['spec']['containers']:
            print("Error: Pod spec has no containers defined.")
            return []

        # Get the first container
        first_container = pod_spec['spec']['containers'][0]

        if 'env' not in first_container:
            print("No environment variables found for the first container.")
            return []

        # Initialize Kubernetes API client inside the function if not passed,
        # but for this script, we'll reuse the one from main.
        # Let's assume the API client is implicitly available or passed.
        # For simplicity, we'll initialize it here if this function were truly standalone.
        try:
            config.load_kube_config()
        except config.ConfigException:
            config.load_incluster_config()
        v1 = client.CoreV1Api()

        # Process each environment variable
        for env_var in first_container['env']:
            env_name = env_var.get('name')
            if not env_name:
                print(f"Warning: Environment variable entry missing 'name'. Skipping: {env_var}")
                continue

            if 'value' in env_var:
                resolved_env_vars.append({'name': env_name, 'value': env_var['value']})
            elif 'valueFrom' in env_var:
                value_from = env_var['valueFrom']

                if 'secretKeyRef' in value_from:
                    secret_ref = value_from['secretKeyRef']
                    secret_name = secret_ref.get('name')
                    secret_key = secret_ref.get('key')
                    optional = secret_ref.get('optional', False)

                    if not secret_name or not secret_key:
                        print(f"Warning: Malformed secretKeyRef for env '{env_name}'. Missing 'name' or 'key'. Skipping.")
                        if not optional:
                            resolved_env_vars.append({'name': env_name, 'value': None})
                        continue

                    try:
                        secret = v1.read_namespaced_secret(name=secret_name, namespace=namespace)
                        if secret.data and secret_key in secret.data:
                            # Secret values are base64 encoded
                            decoded_value = base64.b64decode(secret.data[secret_key]).decode('utf-8')
                            resolved_env_vars.append({'name': env_name, 'value': decoded_value})
                        else:
                            if not optional:
                                print(f"Warning: Secret key '{secret_key}' not found in secret '{secret_name}' in namespace '{namespace}' for env '{env_name}'. Value set to None.")
                                resolved_env_vars.append({'name': env_name, 'value': None})
                            else:
                                print(f"Info: Optional secret key '{secret_key}' not found in secret '{secret_name}' for env '{env_name}'. Skipping.")

                    except ApiException as e:
                        if e.status == 404:
                            if not optional:
                                print(f"Warning: Secret '{secret_name}' not found in namespace '{namespace}' for env '{env_name}'. Value set to None. Status: {e.status}")
                                resolved_env_vars.append({'name': env_name, 'value': None})
                            else:
                                print(f"Info: Optional secret '{secret_name}' not found for env '{env_name}'. Skipping. Status: {e.status}")
                        else:
                            print(f"Error fetching secret '{secret_name}' for env '{env_name}': {e}")
                            if not optional:
                                resolved_env_vars.append({'name': env_name, 'value': None}) # Or re-raise
                    except Exception as e:
                        print(f"An unexpected error occurred processing secret '{secret_name}' for env '{env_name}': {e}")
                        if not optional:
                            resolved_env_vars.append({'name': env_name, 'value': None})

                # You can extend this to handle configMapKeyRef, fieldRef, resourceFieldRef if needed
                elif 'configMapKeyRef' in value_from:
                    print(f"Warning: valueFrom.configMapKeyRef not implemented for env '{env_name}'. Value set to None.")
                    resolved_env_vars.append({'name': env_name, 'value': None})
                elif 'fieldRef' in value_from:
                    print(f"Warning: valueFrom.fieldRef not implemented for env '{env_name}'. Value set to None.")
                    resolved_env_vars.append({'name': env_name, 'value': None})
                elif 'resourceFieldRef' in value_from:
                    print(f"Warning: valueFrom.resourceFieldRef not implemented for env '{env_name}'. Value set to None.")
                    resolved_env_vars.append({'name': env_name, 'value': None})
                else:
                    print(f"Warning: Unsupported valueFrom type for env '{env_name}': {value_from}. Value set to None.")
                    resolved_env_vars.append({'name': env_name, 'value': None})
            else:
                print(f"Warning: Malformed environment variable entry for env '{env_name}'. Neither 'value' nor 'valueFrom' found. Value set to None.")
                resolved_env_vars.append({'name': env_name, 'value': None})

    except yaml.YAMLError as e:
        print(f"Error parsing YAML: {e}")
        return []
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return []

    return resolved_env_vars

def select_item_with_fzf(items: list, prompt: str = "") -> str | None:
    """Use fzf to allow the user to select an item from a list.

    Args:
        items: A list of strings to present to fzf.
        prompt: A prompt string for fzf.

    Returns:
        The selected item string, or None if fzf command fails or user cancels.

    """
    if not items:
        print(f"No items to select for: {prompt}")
        return None

    try:
        # Build the fzf command
        fzf_cmd = ["fzf", "--no-sort", "--header", prompt]

        # Use subprocess to run fzf
        process = subprocess.run(
            fzf_cmd,
            input="\n".join(items),
            capture_output=True,
            text=True,
            check=False,  # Don't raise an exception for non-zero exit code (user cancel)
            encoding='utf-8'  # Ensure consistent encoding
        )

        if process.returncode == 0:  # fzf exited successfully (user selected an item)
            return process.stdout.strip()

        if process.returncode == 130:  # fzf exited with 130 if user pressed Ctrl+C
            print("Selection cancelled by user (Ctrl+C).")
            return None
        print(f"fzf exited with non-zero status {process.returncode}.")
        print(f"Stderr: {process.stderr}")
        return None
    except FileNotFoundError:
        print("Error: 'fzf' command not found. Please install fzf to use this feature.")
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred while running fzf: {e}")
        return None


if __name__ == "__main__":
    try:
        # Load Kubernetes config
        # Tries ~/.kube/config first, then in-cluster config
        try:
            config.load_kube_config()
        except config.ConfigException:
            config.load_incluster_config()
        v1 = client.CoreV1Api()

        print("Fetching namespaces...")
        namespaces = [ns.metadata.name for ns in v1.list_namespace().items]
        selected_namespace = select_item_with_fzf(namespaces, "Select Namespace:")

        if not selected_namespace:
            print("No namespace selected. Exiting.")
            sys.exit(0)

        print(f"Selected namespace: {selected_namespace}")
        print("Fetching pods...")
        pods = [pod.metadata.name for pod in v1.list_namespaced_pod(namespace=selected_namespace).items]
        selected_pod = select_item_with_fzf(pods, f"Select Pod in '{selected_namespace}':")

        if not selected_pod:
            print("No pod selected. Exiting.")
            sys.exit(0)

        print(f"Selected pod: {selected_pod}")

        # Get the full Pod object and convert it to YAML
        pod_obj = v1.read_namespaced_pod(name=selected_pod, namespace=selected_namespace)
        # The .to_dict() method converts the V1Pod object into a serializable dictionary
        pod_spec_yaml_string = yaml.dump(pod_obj.to_dict())

        print(f"\n--- Extracting environment variables for pod '{selected_pod}' in namespace '{selected_namespace}' ---")
        resolved_envs = get_env_vars_from_pod_spec(pod_spec_yaml_string, selected_namespace)

        if resolved_envs:
            print("\nResolved Environment Variables:")
            for env in resolved_envs:
                # Be cautious about printing secret values to console in real-world scenarios.
                # For this example, we show them.
                print(f"  {env['name']}: {env['value']}")
        else:
            print("No environment variables could be resolved or an error occurred.")

    except ApiException as e:
        print(f"Kubernetes API Error: {e}")
        if e.status == 403:
            print("You might not have sufficient permissions to list namespaces/pods or read secrets.")
            print("Ensure your kubeconfig or service account has `get`, `list` on `namespaces`, `pods`, and `secrets`.")
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)
