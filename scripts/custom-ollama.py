#!/var/ossec/framework/python/bin/python3
import sys, json, socket, requests

alert = json.load(open(sys.argv[1]))
hook_url = sys.argv[3]

resume = {k: alert.get(k) for k in ("rule", "agent", "data", "full_log")}
prompt = ("Explique en francais, en 4 lignes, pour un personnel non specialiste : "
          "ce qui s'est passe, la technique MITRE ATT&CK probable, la gravite "
          "et l'action recommandee.\n"
          + json.dumps(resume, ensure_ascii=False)[:3000])

r = requests.post(hook_url, json={"model": "qwen3:1.7b", "prompt": prompt,
                                   "stream": False, "think": False}, timeout=180)

msg = {"integration": "ollama", "ollama": {"explication": r.json().get("response", ""),
       "rule_id": alert["rule"]["id"], "description": alert["rule"]["description"]}}

sock = socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM)
sock.connect("/var/ossec/queue/sockets/queue")
sock.send(f"1:ollama:{json.dumps(msg, ensure_ascii=False)}".encode())
sock.close()
