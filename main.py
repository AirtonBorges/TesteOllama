from llama_cpp import Llama

def main():

    llm = Llama(
        model_path="C:\\Users\\airto\\.lmstudio\\models\\lmstudio-community\\gemma-3-4b-it-GGUF\\gemma-3-4b-it-Q4_K_M.gguf",
        # n_gpu_layers=-1, # Uncomment to use GPU acceleration
        # seed=1337, # Uncomment to set a specific seed
        # n_ctx=2048, # Uncomment to increase the context window
        verbose=False
    )


    stream = llm.create_chat_completion(
        messages=[
            {
                "role": "user",
                "content": "como eu removo os logs do llama.cpp, eu só quero a resposta",
            },
            {
                "role": "system",
                "content": "seja sempre consiso, responda o mais objetivamente possível. você está rodando localmente, numa maquina windows em um script python"
            }
        ],
        max_tokens=512,
        stream=True
    )

    for chunk in stream:
        if chunk.get('delta') == "role": # type: ignore
            print("aqui")
        token = chunk["choices"][0]# type: ignore
        print(token, end="", flush=True)



if __name__ == "__main__":
    main()
