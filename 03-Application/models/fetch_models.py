# Ce script rapatrie une fois pour toutes les poids des modèles NER et d'embeddings 
# depuis HuggingFace pour les stocker en cache local dans 03-Application/models/cache/.
import os
import sys
from pathlib import Path

try:
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
    from core.config import (
        DIR_MODELS as MODELS_DIR,
        NER_MODEL_NAME,
        EMBEDDING_MODEL_NAME,
    )
except ImportError:
    BASE_DIR = Path(__file__).resolve().parent.parent.parent
    MODELS_DIR = BASE_DIR / "03-Application" / "models" / "cache"
    NER_MODEL_NAME = "urchade/gliner_large-v2.1"
    EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

def fetch_ner_model(model_name: str, output_dir: Path):
    """
    Télécharge et met en cache le modèle NER local.
    Tente d'utiliser GLiNER en priorité, avec fallback propre vers dslim/bert-base-NER.
    """
    print(f"[+] Téléchargement du modèle NER Local: {model_name}...")
    ner_target = output_dir / "ner"
    ner_target.mkdir(parents=True, exist_ok=True)

    try:
        from gliner import GLiNER
        model = GLiNER.from_pretrained(model_name)
        model.save_pretrained(str(ner_target))
        print(f"[✓] Modèle GLiNER NER ({model_name}) sauvegardé avec succès dans : {ner_target}")
    except Exception as e:
        fallback_model = "dslim/bert-base-NER"
        print(f"[!] Erreur ou échec GLiNER ({e}).")
        print(f"[➔] Bascule automatique sur le modèle Transformers public : {fallback_model}...")

        from transformers import AutoTokenizer, AutoModelForTokenClassification

        tokenizer = AutoTokenizer.from_pretrained(fallback_model)
        model = AutoModelForTokenClassification.from_pretrained(fallback_model)

        tokenizer.save_pretrained(str(ner_target))
        model.save_pretrained(str(ner_target))
        print(f"[✓] Modèle Transformers NER ({fallback_model}) sauvegardé avec succès dans : {ner_target}")

def fetch_embedding_model(model_name: str, output_dir: Path):
    """
    Télécharge et met en cache le modèle d'embeddings pour l'Agent MITM.
    """
    print(f"[+] Téléchargement du modèle d'Embeddings Local: {model_name}...")
    embedding_target = output_dir / "embeddings"
    embedding_target.mkdir(parents=True, exist_ok=True)

    from sentence_transformers import SentenceTransformer

    model = SentenceTransformer(model_name)
    model.save_pretrained(str(embedding_target))
    print(f"[✓] Modèle SentenceTransformers sauvegardé avec succès dans : {embedding_target}")

def main():
    print("======================================================================")
    print("🛡️ DKG-CyberSec — Initialisation du Socle IA Local (Air-Gapped)")
    print("======================================================================")

    cache_dir = Path(MODELS_DIR)
    cache_dir.mkdir(parents=True, exist_ok=True)
    print(f"[*] Répertoire cible du cache local : {cache_dir.resolve()}")

    try:
        fetch_embedding_model(EMBEDDING_MODEL_NAME, cache_dir)
        fetch_ner_model(NER_MODEL_NAME, cache_dir)
        print("\n[✓] Succès : Tous les modèles IA locaux sont prêts pour l'exécution offline.")
    except Exception as err:
        print(f"\n[❌] Échec lors du téléchargement des modèles : {err}")
        sys.exit(1)

if __name__ == "__main__":
    main()
