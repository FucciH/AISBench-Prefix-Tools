"""Select the CLI used on an SSH host."""
import shlex
import tkinter as tk
from tkinter import ttk

from i18n import LocalizedLabel


def container_cli(backend, address="", namespace=""):
    if backend == "docker":
        return "docker"
    if backend != "nerdctl":
        raise ValueError(f"Unknown container CLI: {backend}")
    args = ["nerdctl"]
    if address.strip():
        args.extend(["--address", address.strip()])
    if namespace.strip():
        args.extend(["--namespace", namespace.strip()])
    return shlex.join(args)


class RuntimeSelector(tk.Frame):
    def __init__(self, parent, variables, background):
        super().__init__(parent, bg=background)
        self.backend = variables["backend"] = tk.StringVar(value="docker")
        self.address = variables["address"] = tk.StringVar()
        self.namespace = variables["namespace"] = tk.StringVar()
        backend = ttk.Combobox(self, textvariable=self.backend, state="readonly",
                               values=("docker", "nerdctl"), width=9)
        backend.pack(side=tk.LEFT)
        self.options = tk.Frame(self, bg=background)
        for label, var in (("Socket", self.address), ("Namespace", self.namespace)):
            LocalizedLabel(self.options, text=label, bg=background).pack(side=tk.LEFT, padx=4)
            tk.Entry(self.options, textvariable=var, width=17).pack(side=tk.LEFT)
        self.backend.trace_add("write", self._show_options)

    def _show_options(self, *_):
        if self.backend.get() == "nerdctl":
            self.options.pack(side=tk.LEFT)
        else:
            self.options.pack_forget()

    def command(self):
        return container_cli(self.backend.get(), self.address.get(), self.namespace.get())
