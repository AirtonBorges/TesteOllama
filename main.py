from llama_cpp import Llama

def main():

    llm = Llama(
        model_path="C:\\Users\\airto\\.lmstudio\\models\\lmstudio-community\\gemma-3-4b-it-GGUF\\gemma-3-4b-it-Q4_K_M.gguf",
        # n_gpu_layers=-1, # Uncomment to use GPU acceleration
        # seed=1337, # Uncomment to set a specific seed
        n_ctx=2048,
        verbose=False,
    )

    pergunta = input("digite uma pergunta: ")
    with open("rag.txt", "r", encoding="utf-8") as f:
        document_content = f.read()

    stream = llm.create_chat_completion(
        messages=[
            {
                "role": "user",
                "content": pergunta,
            },
            {
                "role": "system",
                "content": f"seja sempre consiso, responda o mais objetivamente possível. você está rodando localmente, numa maquina windows em um script python. responda perguntas sobre esse documento: {document_content}"
            }
        ],
        max_tokens=4096,
        stream=True
    )

    print("====== Resposta ======")
    for chunk in stream:
        delta = chunk["choices"][0]["delta"] # type: ignore
        if not "content" in delta:
            continue

        print(delta["content"], end="", flush=True) # type: ignore

if __name__ == "__main__":
    main()
