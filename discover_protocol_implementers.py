import inspect
import typing
import importlib
import pkgutil
import sys
from typing import Protocol

def is_protocol(cls):
    return (
        isinstance(cls, type)
        and issubclass(cls, Protocol)
        and cls is not Protocol
        and getattr(cls, '_is_protocol', False)
    )

def get_protocol_members(protocol_cls):
    members = {}
    for name, value in protocol_cls.__dict__.items():
        if not name.startswith('_'):
            members[name] = value
    return members

def implements_protocol(cls, protocol_cls):
    protocol_members = get_protocol_members(protocol_cls)
    for name in protocol_members:
        if not hasattr(cls, name):
            return False
    return True

def iter_modules_recursive(package):
    """Yield all modules in a package, recursively."""
    if hasattr(package, '__path__'):
        for finder, name, ispkg in pkgutil.walk_packages(package.__path__, package.__name__ + "."):
            try:
                module = importlib.import_module(name)
                yield module
            except Exception:
                continue
    else:
        yield package

def find_protocols_and_implementers(module_name):
    root_module = importlib.import_module(module_name)
    all_classes = []
    all_protocols = []

    for module in iter_modules_recursive(root_module):
        classes = [
            obj for name, obj in inspect.getmembers(module, inspect.isclass)
            if obj.__module__ == module.__name__
        ]
        all_classes.extend(classes)
        all_protocols.extend([cls for cls in classes if is_protocol(cls)])

    results = {}
    for protocol in set(all_protocols):
        implementers = [
            cls for cls in set(all_classes)
            if cls is not protocol and implements_protocol(cls, protocol)
        ]
        results[protocol.__module__ + "." + protocol.__name__] = [
            cls.__module__ + "." + cls.__name__ for cls in implementers
        ]
    return results

if __name__ == "__main__":
    module_name = sys.argv[1]
    results = find_protocols_and_implementers(module_name)
    for proto, impls in results.items():
        print(f"Protocol: {proto}")
        for impl in impls:
            print(f"  Implements: {impl}")