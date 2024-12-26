# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "tqdm",
#     "requests",
#     "rich",
# ]
# ///
import os
import json
import requests
import subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm
from rich.console import Console
from rich.table import Table

# Create survey directory
SURVEY_DIR = Path.home() / "pypisurvey"
SURVEY_DIR.mkdir(exist_ok=True)

# Configurable number of packages to consider
DEFAULT_PACKAGE_COUNT = 100

# Initialize rich console
console = Console()

# 1. Get the most popular Python packages from PyPI
def get_popular_packages(limit=DEFAULT_PACKAGE_COUNT):
    url = "https://hugovk.github.io/top-pypi-packages/top-pypi-packages-30-days.json"
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    return [pkg["project"] for pkg in data["rows"][:limit]]

# 2. Filter for pure Python packages
def is_pure_python_package(package_name):
    url = f"https://pypi.org/pypi/{package_name}/json"
    response = requests.get(url)
    if response.status_code != 200:
        return False
    data = response.json()
    try:
        # Check wheels for "py3-none-any" compatibility
        for release in data["releases"].values():
            for file in release:
                if file["filename"].endswith(".whl") and "py3-none-any" in file["filename"]:
                    return True
        return False
    except KeyError:
        return False

# 3. Clone or download source repository
def clone_repository(repo_url, package_name):
    repo_path = SURVEY_DIR / package_name
    if repo_path.exists():
        return repo_path

    try:
        subprocess.run(["git", "clone", repo_url, str(repo_path)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    except subprocess.CalledProcessError as e:
        return str(e)
    return repo_path

# 4. Analyze repository for build information
def analyze_repository(repo_path):
    repo_path = Path(repo_path)
    build_info = {
        "pyproject.toml": (repo_path / "pyproject.toml").exists(),
        "setup.py": (repo_path / "setup.py").exists(),
        "static_version_file": None,
        "git_tag_version": False,
        "build_backend": None,
        "setuptools_scm": False,
        "hatch_vcs": False,
    }

    # Check for static version file (e.g., version.py)
    for root, _, files in os.walk(repo_path):
        for file in files:
            if "version" in file.lower() and file.endswith(".py"):
                build_info["static_version_file"] = os.path.join(root, file)
                break

    # Check for Git tag version (requires being in a git repo)
    try:
        result = subprocess.run(
            ["git", "describe", "--tags"], cwd=repo_path, stdout=subprocess.PIPE, stderr=subprocess.PIPE
        )
        if result.returncode == 0:
            build_info["git_tag_version"] = True
    except Exception:
        pass

    # Check pyproject.toml for build-backend and hatch-vcs
    pyproject_path = repo_path / "pyproject.toml"
    if pyproject_path.exists():
        try:
            with open(pyproject_path) as f:
                for line in f:
                    if "build-backend" in line:
                        build_info["build_backend"] = line.split("=")[1].strip().strip('"').strip("'")
                    if "hatch-vcs" in line:
                        build_info["hatch_vcs"] = True
                    if "setuptools_scm" in line:
                        build_info["setuptools_scm"] = True
        except Exception:
            pass

    # Check setup.py for setuptools_scm
    setup_path = repo_path / "setup.py"
    if setup_path.exists():
        try:
            with open(setup_path) as f:
                for line in f:
                    if "setuptools_scm" in line:
                        build_info["setuptools_scm"] = True
        except Exception:
            pass

    return build_info

# Main workflow
def main():
    package_count = int(input("Enter the number of top packages to consider (default: 100): ") or DEFAULT_PACKAGE_COUNT)
    packages = get_popular_packages(limit=package_count)

    console.print(f"[bold]Filtering {len(packages)} packages for pure Python compatibility...[/bold]")
    pure_python_packages = []
    with ThreadPoolExecutor() as executor:
        future_to_package = {executor.submit(is_pure_python_package, pkg): pkg for pkg in packages}
        for future in tqdm(as_completed(future_to_package), total=len(packages), desc="Filtering"):
            package = future_to_package[future]
            if future.result():
                pure_python_packages.append(package)

    console.print(f"[bold green]Found {len(pure_python_packages)} pure Python packages.[/bold green]")
    results = {}
    failures = {}

    def process_package(package):
        url = f"https://pypi.org/pypi/{package}/json"
        response = requests.get(url)
        data = response.json()
        repo_urls = data["info"].get("project_urls", {})
        repo_url = None

        # Match a source/repo URL or GitHub project link
        for name, link in repo_urls.items():
            if "source" in name.lower() or "repo" in name.lower() or (
              "github.com" in link 
              and not "/blob/" in link 
              and not link.endswith("/issues")
              and not "/actions" in link
              and "/sponsors/" not in link):
                repo_url = link
                break

        if not repo_url:
            return package, None, "No source repository URL"

        repo_path = clone_repository(repo_url, package)
        if isinstance(repo_path, str):  # If error message returned
            return package, None, repo_path
        if not repo_path:
            return package, None, "Unknown error"

        build_info = analyze_repository(repo_path)
        return package, build_info, None

    console.print("[bold]Cloning and analyzing repositories...[/bold]")
    with ThreadPoolExecutor() as executor:
        future_to_package = {executor.submit(process_package, pkg): pkg for pkg in pure_python_packages}
        for future in tqdm(as_completed(future_to_package), total=len(pure_python_packages), desc="Analyzing"):
            package, build_info, error = future.result()
            if error:
                failures[package] = error
            elif build_info:
                results[package] = build_info

    # Save results to a JSON file
    results_path = SURVEY_DIR / "results.json"
    with open(results_path, "w") as f:
        json.dump(results, f, indent=4)

    console.print("\n[bold green]Survey Results saved to results.json.[/bold green]")

    # Display results table
    table = Table(title="Survey Results")
    table.add_column("Package", style="cyan", no_wrap=True)
    table.add_column("Build Backend", style="magenta")
    table.add_column("Setuptools SCM", justify="center")
    table.add_column("Hatch VCS", justify="center")

    for package, info in results.items():
        table.add_row(
            f"[link=https://pypi.org/project/{package}/]{package}[/link]",
            info.get("build_backend", "N/A"),
            "Yes" if info.get("setuptools_scm") else "No",
            "Yes" if info.get("hatch_vcs") else "No",
        )

    console.print(table)

    # Display failures table
    if failures:
        failure_table = Table(title="Failures")
        failure_table.add_column("Package", style="red", no_wrap=True)
        failure_table.add_column("Reason", style="yellow")

        for package, reason in failures.items():
            failure_table.add_row(f"[link=https://pypi.org/project/{package}/]{package}[/link]", reason)

        console.print(failure_table)

    # Display summary statistics
    summary_table = Table(title="Summary Statistics")
    summary_table.add_column("Build Backend", style="green")
    summary_table.add_column("Count", justify="right")

    build_backend_counts = {}
    setuptools_scm_count = 0
    hatch_vcs_count = 0

    for info in results.values():
        backend = info.get("build_backend", "N/A")
        build_backend_counts[backend] = build_backend_counts.get(backend, 0) + 1
        if info.get("setuptools_scm"):
            setuptools_scm_count += 1
        if info.get("hatch_vcs"):
            hatch_vcs_count += 1

    for backend, count in sorted(build_backend_counts.items(), key=lambda x: x[1], reverse=True):
        summary_table.add_row(backend, str(count))

    console.print(summary_table)

    console.print("\n[bold green]Additional Statistics:[/bold green]")
    console.print(f"[green]Pure Python Packages Analyzed:[/green] {len(results)}")
    console.print(f"[green]Percentage of Pure Python Packages:[/green] {len(results) / len(pure_python_packages) * 100:.2f}%")
    console.print(f"[green]Setuptools SCM Usage:[/green] {setuptools_scm_count}")
    console.print(f"[green]Hatch VCS Usage:[/green] {hatch_vcs_count}")

if __name__ == "__main__":
    main()
