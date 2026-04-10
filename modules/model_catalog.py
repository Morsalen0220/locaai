from pathlib import Path

from modules import shared


def _entry(label, repo_id, size, description, category, filename=None, source_type="Official"):
    return {
        "label": label,
        "name": label.split("] ", 1)[1] if "] " in label else label,
        "repo_id": repo_id,
        "filename": filename,
        "size": size,
        "description": description,
        "category": category,
        "source_type": source_type,
    }


MODEL_CATALOG = [
    _entry("[Official] Qwen2.5 0.5B Instruct", "Qwen/Qwen2.5-0.5B-Instruct-GGUF", "0.5B params • Q4 ~0.45 GB", "Small official Qwen chat model for very low-RAM systems.", "Official chat/instruct"),
    _entry("[Official] Qwen2.5 1.5B Instruct", "Qwen/Qwen2.5-1.5B-Instruct-GGUF", "1.5B params • Q4 ~1.1 GB", "One of the best lightweight official CPU models.", "Official chat/instruct", filename="qwen2.5-1.5b-instruct-q4_k_m.gguf"),
    _entry("[Official] Qwen2.5 3B Instruct", "Qwen/Qwen2.5-3B-Instruct-GGUF", "3B params • Q4 ~1.9 GB", "Great quality/speed balance for CPU-only use.", "Official chat/instruct", filename="qwen2.5-3b-instruct-q4_k_m.gguf"),
    _entry("[Official] Qwen2.5 7B Instruct", "Qwen/Qwen2.5-7B-Instruct-GGUF", "7B params • Q4 ~4.7 GB", "Strong official general chat model if you have enough RAM.", "Official chat/instruct"),
    _entry("[Official] Qwen2.5 14B Instruct", "Qwen/Qwen2.5-14B-Instruct-GGUF", "14B params • Q4 ~8.8 GB", "High-quality official Qwen model, heavier on CPU.", "Official chat/instruct"),
    _entry("[Official] Qwen2.5 32B Instruct", "Qwen/Qwen2.5-32B-Instruct-GGUF", "32B params • Q4 ~19 GB", "Large official Qwen model for strong quality on high-RAM machines.", "Official chat/instruct"),
    _entry("[Official] Qwen2.5 72B Instruct", "Qwen/Qwen2.5-72B-Instruct-GGUF", "72B params • Q4 ~42 GB", "Huge official Qwen model; only for very large RAM systems.", "Official chat/instruct"),
    _entry("[Official] Qwen2.5 Coder 0.5B Instruct", "Qwen/Qwen2.5-Coder-0.5B-Instruct-GGUF", "0.5B params • Q4 ~0.45 GB", "Official coding-focused mini model.", "Official chat/instruct"),
    _entry("[Official] Qwen2.5 Coder 1.5B Instruct", "Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF", "1.5B params • Q4 ~1.1 GB", "Lightweight official coding model.", "Official chat/instruct"),
    _entry("[Official] Qwen2.5 Coder 3B Instruct", "Qwen/Qwen2.5-Coder-3B-Instruct-GGUF", "3B params • Q4 ~1.9 GB", "Good coding/chat balance for CPU use.", "Official chat/instruct"),
    _entry("[Official] Qwen2.5 Coder 7B Instruct", "Qwen/Qwen2.5-Coder-7B-Instruct-GGUF", "7B params • Q4 ~4.7 GB", "Stronger official coder model.", "Official chat/instruct"),
    _entry("[Official] Qwen2.5 Coder 14B Instruct", "Qwen/Qwen2.5-Coder-14B-Instruct-GGUF", "14B params • Q4 ~8.8 GB", "Large official coding model.", "Official chat/instruct"),
    _entry("[Official] Qwen2.5 Coder 32B Instruct", "Qwen/Qwen2.5-Coder-32B-Instruct-GGUF", "32B params • Q4 ~19 GB", "Very large official coder model.", "Official chat/instruct"),
    _entry("[Official] Qwen3 0.6B", "Qwen/Qwen3-0.6B-GGUF", "0.6B params • Q4 ~0.5 GB", "Latest small Qwen generation in GGUF form.", "Official chat/instruct"),
    _entry("[Official] Qwen3 1.7B", "Qwen/Qwen3-1.7B-GGUF", "1.7B params • Q4 ~1.2 GB", "Small modern Qwen chat model.", "Official chat/instruct"),
    _entry("[Official] Qwen3 4B", "Qwen/Qwen3-4B-GGUF", "4B params • Q4 ~2.6 GB", "Modern mid-size Qwen option for CPU.", "Official chat/instruct"),
    _entry("[Official] Qwen3 8B", "Qwen/Qwen3-8B-GGUF", "8B params • Q4 ~4.9 GB", "Strong official Qwen generation if you have enough RAM.", "Official chat/instruct"),
    _entry("[Official] Qwen3 14B", "Qwen/Qwen3-14B-GGUF", "14B params • Q4 ~8.8 GB", "Larger official Qwen generation.", "Official chat/instruct"),
    _entry("[Official] Qwen3 32B", "Qwen/Qwen3-32B-GGUF", "32B params • Q4 ~19 GB", "Large official Qwen generation.", "Official chat/instruct"),
    _entry("[Official] Qwen3 Next 80B A3B Instruct", "Qwen/Qwen3-Next-80B-A3B-Instruct-GGUF", "80B total / 3B active • Q4 ~18 GB", "Mixture-of-experts official Qwen model.", "Official chat/instruct"),
    _entry("[Official] Gemma 2 2B IT", "google/gemma-2-2b-it-GGUF", "2B params • Q4 ~1.6 GB", "Official Google Gemma instruction-tuned model.", "Official chat/instruct"),
    _entry("[Official] Gemma 2 9B IT", "google/gemma-2-9b-it-GGUF", "9B params • Q4 ~5.5 GB", "Official Google Gemma 2 model for stronger chat quality.", "Official chat/instruct"),
    _entry("[Official] Phi-3 Mini 4K Instruct", "microsoft/Phi-3-mini-4k-instruct-gguf", "3.8B params • Q4 ~2.4 GB", "Official Microsoft Phi chat model with compact context.", "Official chat/instruct"),
    _entry("[Official] Phi-3 Mini 128K Instruct", "microsoft/Phi-3-mini-128k-instruct-gguf", "3.8B params • Q4 ~2.4 GB", "Official Phi model with long context.", "Official chat/instruct"),
    _entry("[Official] Phi-3 Small 8K Instruct", "microsoft/Phi-3-small-8k-instruct-gguf", "7B params • Q4 ~4.3 GB", "Official Microsoft Phi small model.", "Official chat/instruct"),
    _entry("[Official] Phi-3 Small 128K Instruct", "microsoft/Phi-3-small-128k-instruct-gguf", "7B params • Q4 ~4.3 GB", "Official long-context Phi small model.", "Official chat/instruct"),
    _entry("[Official] Phi-3 Medium 4K Instruct", "microsoft/Phi-3-medium-4k-instruct-gguf", "14B params • Q4 ~8.4 GB", "Official Microsoft Phi medium model.", "Official chat/instruct"),
    _entry("[Official] Phi-3 Medium 128K Instruct", "microsoft/Phi-3-medium-128k-instruct-gguf", "14B params • Q4 ~8.4 GB", "Official long-context Phi medium model.", "Official chat/instruct"),
    _entry("[Mirror of Meta] Llama 3.2 1B Instruct", "bartowski/Llama-3.2-1B-Instruct-GGUF", "1B params • Q4 ~0.8 GB", "Meta chat model mirrored in GGUF by a trusted community publisher.", "Official chat/instruct", source_type="Mirror"),
    _entry("[Mirror of Meta] Llama 3.2 3B Instruct", "bartowski/Llama-3.2-3B-Instruct-GGUF", "3B params • Q4 ~2.0 GB", "Meta chat model mirrored in GGUF by a trusted community publisher.", "Official chat/instruct", source_type="Mirror"),
    _entry("[Mirror of Meta] Llama 3.1 8B Instruct", "bartowski/Meta-Llama-3.1-8B-Instruct-GGUF", "8B params • Q4 ~4.9 GB", "Very popular Meta instruct model in GGUF mirror form.", "Official chat/instruct", source_type="Mirror"),
    _entry("[Mirror of Meta] Llama 3.1 70B Instruct", "bartowski/Meta-Llama-3.1-70B-Instruct-GGUF", "70B params • Q4 ~40 GB", "Large Meta instruct model mirrored in GGUF form.", "Official chat/instruct", source_type="Mirror"),
    _entry("[Mirror of Meta] Llama 3.3 70B Instruct", "bartowski/Llama-3.3-70B-Instruct-GGUF", "70B params • Q4 ~40 GB", "Newer large Meta instruct family mirror.", "Official chat/instruct", source_type="Mirror"),
    _entry("[Mirror of Meta] Llama 3.1 405B Instruct", "bartowski/Meta-Llama-3.1-405B-Instruct-GGUF", "405B params • Q4 very large", "Huge Meta instruct mirror for workstation/server use only.", "Official chat/instruct", source_type="Mirror"),
    _entry("[Uncensored] Qwen2.5 14B Abliterated v2", "Triangle104/Qwen2.5-14B-Instruct-abliterated-v2-Q4_K_S-GGUF", "14B params • Q4_K_S ~8.5 GB", "Popular abliterated Qwen2.5 release.", "Popular uncensored", filename="qwen2.5-14b-instruct-abliterated-v2-q4_k_s.gguf", source_type="Community"),
    _entry("[Uncensored] Qwen3 4B Abliterated", "Mungert/Qwen3-4B-abliterated-GGUF", "4B params • Q4 ~2.6 GB", "Popular smaller uncensored Qwen3 variant.", "Popular uncensored", source_type="Community"),
    _entry("[Uncensored] Qwen3 8B Abliterated", "Mungert/Qwen3-8B-abliterated-GGUF", "8B params • Q4 ~4.9 GB", "Popular mid-size abliterated Qwen3.", "Popular uncensored", source_type="Community"),
    _entry("[Uncensored] Qwen3 14B Abliterated", "Disya/Qwen3-14B-abliterated-Q4_K_M-GGUF", "14B params • Q4_K_M ~8.8 GB", "Widely shared uncensored Qwen3 14B build.", "Popular uncensored", filename="qwen3-14b-abliterated-q4_k_m.gguf", source_type="Community"),
    _entry("[Uncensored] Qwen3 16B A3B Abliterated Q4", "Triangle104/Qwen3-16B-A3B-abliterated-Q4_K_M-GGUF", "16B total / 3B active • Q4 ~3.0 GB", "Popular MoE-style abliterated Qwen3 release.", "Popular uncensored", filename="qwen3-16b-a3b-abliterated-q4_k_m.gguf", source_type="Community"),
    _entry("[Uncensored] Qwen3 16B A3B Abliterated Q5", "Triangle104/Qwen3-16B-A3B-abliterated-Q5_K_M-GGUF", "16B total / 3B active • Q5 ~3.6 GB", "Higher-quality Q5 build of the same uncensored MoE model.", "Popular uncensored", filename="qwen3-16b-a3b-abliterated-q5_k_m.gguf", source_type="Community"),
    _entry("[Uncensored] Qwen3 16B A3B Abliterated Q6", "Triangle104/Qwen3-16B-A3B-abliterated-Q6_K-GGUF", "16B total / 3B active • Q6 ~4.2 GB", "Heavier but cleaner Q6 version.", "Popular uncensored", filename="qwen3-16b-a3b-abliterated-q6_k.gguf", source_type="Community"),
    _entry("[Uncensored] Qwen3 30B A3B Abliterated Q4", "Triangle104/Qwen3-30B-A3B-abliterated-Q4_K_M-GGUF", "30B total / 3B active • Q4 ~3.3 GB", "Popular larger MoE uncensored option.", "Popular uncensored", filename="qwen3-30b-a3b-abliterated-q4_k_m.gguf", source_type="Community"),
    _entry("[Uncensored] Qwen3 30B A3B Abliterated Q6", "Triangle104/Qwen3-30B-A3B-abliterated-Q6_K-GGUF", "30B total / 3B active • Q6 ~4.8 GB", "Heavier high-quality MoE uncensored variant.", "Popular uncensored", filename="qwen3-30b-a3b-abliterated-q6_k.gguf", source_type="Community"),
    _entry("[Uncensored] Llama 3.1 8B Abliterated", "Mungert/Llama-3.1-8B-Instruct-abliterated-GGUF", "8B params • Q4 ~4.9 GB", "Popular abliterated Meta-family model.", "Popular uncensored", source_type="Community"),
    _entry("[Uncensored] Dolphin 3.0 Llama 3.1 8B", "cognitivecomputations/Dolphin3.0-Llama3.1-8B-GGUF", "8B params • Q4 ~4.9 GB", "Popular uncensored-ish assistant style model.", "Popular uncensored", source_type="Community"),
    _entry("[Uncensored] Dolphin 3.0 Mistral 24B", "cognitivecomputations/Dolphin3.0-Mistral-24B-GGUF", "24B params • Q4 ~14 GB", "Larger Dolphin variant for stronger open responses.", "Popular uncensored", source_type="Community"),
]


def get_catalog_choices():
    return [item["label"] for item in MODEL_CATALOG]


def get_default_catalog_entry():
    return MODEL_CATALOG[0] if MODEL_CATALOG else None


def get_catalog_entry(label):
    for item in MODEL_CATALOG:
        if item["label"] == label:
            return item

    return None


def _get_repo_output_folder(entry):
    parts = entry["repo_id"].split("/")
    if len(parts) >= 2:
        return Path(shared.args.model_dir) / f"{parts[-2]}_{parts[-1]}"

    return Path(shared.args.model_dir)


def get_catalog_model_path(label):
    entry = get_catalog_entry(label)
    if entry is None:
        return None

    model_dir = Path(shared.args.model_dir)
    if entry["filename"]:
        path = model_dir / entry["filename"]
        if path.exists():
            return path

    repo_folder = _get_repo_output_folder(entry)
    if repo_folder.exists():
        ggufs = sorted(repo_folder.glob("*.gguf"))
        if ggufs:
            return ggufs[0]

    return None


def get_catalog_status(label):
    return get_catalog_model_path(label) is not None


def get_catalog_markdown(label):
    entry = get_catalog_entry(label)
    if entry is None:
        return "Select a preset model to see its details."

    model_path = get_catalog_model_path(label)
    status = "Downloaded" if model_path else "Not downloaded"
    source_url = f"https://huggingface.co/{entry['repo_id']}"

    lines = [
        f"### {entry['name']}",
        "",
        f"- Category: **{entry['category']}**",
        f"- Source type: **{entry['source_type']}**",
        f"- Status: **{status}**",
        f"- Approx size: **{entry['size']}**",
        f"- Repo: [{entry['repo_id']}]({source_url})",
    ]

    if entry["filename"]:
        direct_url = f"{source_url}/resolve/main/{entry['filename']}?download=true"
        lines.append(f"- File: `{entry['filename']}`")
        lines.append(f"- Direct file: [{entry['filename']}]({direct_url})")
    else:
        lines.append("- Direct file: Open the repo page to choose a GGUF file, or use the preset button and let the downloader pick a default GGUF automatically when possible.")

    lines.append(f"- Notes: {entry['description']}")

    if model_path:
        lines.append(f"- Local file: `{model_path}`")

    return "\n".join(lines)
