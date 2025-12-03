# Generator

The generator is the component in charge of retrieving the query and the knowledge component and mix them togheter to create a comprhensive answer to the query.
This component is usually an LLM. To host an LLM there are two possibilities: Ollama and Llama.cpp.

### Ollama
It is built on top of Llama.cpp and it is a simpler wrapper used to create chatbots the easy and quick way.

## Goal

The Goal is to create a hosted pod that is capable of answering simple question using a POST api to the pod and then the model hosted inside.


### Ollama
To Create the Ollama deployment just docker compose up the deployment and we are ready to test it.

`default@NodeFacNew:~/Documents/Manuel/Generator/Ollama$ docker compose up -d
WARN[0000] /home/default/Documents/Manuel/Generator/docker-compose.yml: the attribute `version` is obsolete, it will be ignored, please remove it to avoid potential confusion 
[+] Running 3/3
 ✔ Network generator_default     Created                                                                                                                 0.0s 
 ✔ Volume generator_ollama_data  Created                                                                                                                 0.0s 
 ✔ Container ollama              Started                                                                                                                 0.3s 
default@NodeFacNew:~/Documents/Manuel/Generator/Ollama$ docker ps
CONTAINER ID   IMAGE                  COMMAND               CREATED         STATUS         PORTS                                             NAMES
57d1ac3e641e   ollama/ollama:latest   "/bin/ollama serve"   5 seconds ago   Up 4 seconds   0.0.0.0:11434->11434/tcp, [::]:11434->11434/tcp   ollama
default@NodeFacNew:~/Documents/Manuel/Generator/Ollama$ docker exec -it ollama ollama pull mistral:7b-instruct-v0.2-q4_0
pulling manifest 
pulling e8a35b5937a5: 100% ▕████████████████████████████████████████████████████████████████████████████████████████████████▏ 4.1 GB                         
pulling 43070e2d4e53: 100% ▕████████████████████████████████████████████████████████████████████████████████████████████████▏  11 KB                         
pulling e6836092461f: 100% ▕████████████████████████████████████████████████████████████████████████████████████████████████▏   42 B                         
pulling ed11eda7790d: 100% ▕████████████████████████████████████████████████████████████████████████████████████████████████▏   30 B                         
pulling f9b1e3196ecf: 100% ▕████████████████████████████████████████████████████████████████████████████████████████████████▏  483 B                         
verifying sha256 digest 
writing manifest 
success 
default@NodeFacNew:~/Documents/Manuel/Generator/Ollama$ docker exec -it ollama ollama run mistral:7b-instruct-v0.2-q4_0
>>> forza napoli
 Forza Napoli is an expression used by the fans of SSC Napoli, a professional football club based in Naples, Italy. "Forza" means "force" or "power" in 
Italian and "Napoli" refers to the city where the team is located. The phrase is used to show support and enthusiasm for the team. It can be translated 
as "Come on Napoli!" or "Go Napoli!" in English.
`
