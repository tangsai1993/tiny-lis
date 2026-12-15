// Entrypoint shim: run the Python solution in main.py.
import { execFileSync } from "node:child_process";
execFileSync("python3", ["main.py"], { stdio: "inherit" });
