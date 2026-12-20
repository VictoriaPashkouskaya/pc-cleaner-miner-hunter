#!/usr/bin/env python3
"""PC Cleaner: procesos sospechosos/mineros Windows/Linux, solo informe, no borra sin confirmación."""
import argparse, json, platform, subprocess, os
KEYWORDS=["miner","xmrig","cpuminer","minerd","nicehash","claymore","phoenixminer","lolminer","t-rex","nbminer","gminer","ethminer"]
def run(cmd):
    try:
        r=subprocess.run(cmd,capture_output=True,text=True,timeout=8,shell=isinstance(cmd,str))
        return r.stdout.strip()
    except Exception as e: return str(e)
def processes():
    if platform.system()=="Windows":
        return run(["powershell","-Command","Get-Process | Select-Object Id,ProcessName,CPU,WS | ConvertTo-Json"])
    return run(["ps","aux","--sort=-%cpu"])
def main():
    p=argparse.ArgumentParser(); p.add_argument("--json",action="store_true"); a=p.parse_args()
    raw=processes(); hits=[line for line in raw.splitlines() if any(k in line.lower() for k in KEYWORDS)]
    data={"system":platform.platform(),"suspicious":hits,"top_processes":raw.splitlines()[:30],"note":"Solo informe. Revisar antes de matar/borrar."}
    print(json.dumps(data,indent=2,ensure_ascii=False) if a.json else "\n".join(hits or ["Mineros no encontrados por nombre"])+"\n"+data["note"])
if __name__=="__main__": main()
