#!/usr/bin/env uv run --script
# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "kubernetes",
#     "pyyaml",
#     "certifi",
#     "urllib3<2.4", # Avoid EKS bug https://github.com/kubernetes-client/python/issues/2394
# ]
# ///
import base64
import subprocess
import sys

import yaml
from kubernetes import client, config
from kubernetes.client.rest import ApiException


from typing import List, Dict, Optional

def get_env_vars_from_pod_obj(
    pod_obj: client.V1Pod,
    namespace: str,
    v1_api: client.CoreV1Api # Pass the API client directly
) -> list[dict[str, str | None]]:
    """
    Extracts environment variables for the first container from a Kubernetes V1Pod object,
    and resolves secretKeyRef values using the Kubernetes API.

    Args:
        pod_obj: The Kubernetes V1Pod object.
        namespace: The Kubernetes namespace where the Pod (and secrets) exist.
        v1_api: An initialized CoreV1Api client instance.

    Returns:
        A list of dictionaries, where each dictionary represents an environment
        variable with 'name' and 'value'. 'value' will be None if a secret
        cannot be resolved and is not optional.
    """
    resolved_env_vars: list[dict[str, str | None]] = []

    try:
        # Access attributes directly from the V1Pod object
        if not pod_obj.spec:
            print("Error: Pod object has no 'spec' defined.")
            return []

        if not pod_obj.spec.containers:
            print("Error: Pod object has no containers defined in its spec.")
            return []

        # Get the first container object
        first_container = pod_obj.spec.containers[0]

        if not first_container.env: # The 'env' attribute might be None if no env vars are defined
            print("No environment variables found for the first container.")
            return []

        # Process each V1EnvVar object
        for env_var in first_container.env:
            env_name = env_var.name
            if not env_name:
                print(f"Warning: Environment variable entry missing 'name'. Skipping: {env_var}")
                continue

            if env_var.value is not None: # Direct value is present
                resolved_env_vars.append({'name': env_name, 'value': env_var.value})
            elif env_var.value_from is not None: # Value is from a source (secretKeyRef, configMapKeyRef, etc.)
                value_from = env_var.value_from

                if value_from.secret_key_ref:
                    secret_ref = value_from.secret_key_ref
                    secret_name = secret_ref.name
                    secret_key = secret_ref.key
                    # The 'optional' attribute can be None, so default to False
                    optional = secret_ref.optional if secret_ref.optional is not None else False

                    if not secret_name or not secret_key:
                        print(f"Warning: Malformed secretKeyRef for env '{env_name}'. Missing 'name' or 'key'. Skipping.")
                        if not optional:
                            resolved_env_vars.append({'name': env_name, 'value': None})
                        continue

                    try:
                        secret = v1_api.read_namespaced_secret(name=secret_name, namespace=namespace)
                        if secret.data and secret_key in secret.data:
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
                                resolved_env_vars.append({'name': env_name, 'value': None})
                    except Exception as e:
                        print(f"An unexpected error occurred processing secret '{secret_name}' for env '{env_name}': {e}")
                        if not optional:
                            resolved_env_vars.append({'name': env_name, 'value': None})

                elif value_from.config_map_key_ref:
                    print(f"Warning: valueFrom.configMapKeyRef not implemented for env '{env_name}'. Value set to None.")
                    resolved_env_vars.append({'name': env_name, 'value': None})
                elif value_from.field_ref:
                    print(f"Warning: valueFrom.fieldRef not implemented for env '{env_name}'. Value set to None.")
                    resolved_env_vars.append({'name': env_name, 'value': None})
                elif value_from.resource_field_ref:
                    print(f"Warning: valueFrom.resourceFieldRef not implemented for env '{env_name}'. Value set to None.")
                    resolved_env_vars.append({'name': env_name, 'value': None})
                else:
                    print(f"Warning: Unsupported valueFrom type for env '{env_name}': {value_from}. Value set to None.")
                    resolved_env_vars.append({'name': env_name, 'value': None})
            else:
                print(f"Warning: Malformed environment variable entry for env '{env_name}'. Neither 'value' nor 'valueFrom' found. Value set to None.")
                resolved_env_vars.append({'name': env_name, 'value': None})

    except Exception as e:
        print(f"An unexpected error occurred while processing Pod object: {e}")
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
            print("Loaded kubeconfig")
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

        # Pass the V1Pod object and the v1_api client directly
        resolved_envs = get_env_vars_from_pod_obj(pod_obj, selected_namespace, v1)

        if resolved_envs:
            print("\nResolved Environment Variables:")
            for env in resolved_envs:
                # Be cautious about printing secret values to console in real-world scenarios.
                print(f"  {env['name']}: {env['value']}")
        else:
            print("No environment variables could be resolved or an error occurred.")
        # # The .to_dict() method converts the V1Pod object into a serializable dictionary
        # pod_spec_yaml_string = yaml.dump(pod_obj.to_dict())

        # print(f"\n--- Extracting environment variables for pod '{selected_pod}' in namespace '{selected_namespace}' ---")
        # resolved_envs = get_env_vars_from_pod_spec(pod_spec_yaml_string, selected_namespace)

        if resolved_envs:
            print("\nResolved Environment Variables:")
            for env in resolved_envs:
                # Be cautious about printing secret values to console in real-world scenarios.
                # For this example, we show them.
                print(f"  {env['name']}={env['value']}")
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
