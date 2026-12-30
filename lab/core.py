from .local_model import complete
import json
SOURCE="https://klassifikationen.bfarm.de/icd-10-gm/kode-suche/htmlgm2026/"
GLOSSARY={
    "I10":{"de":"Diese Kategorie bezeichnet primären Bluthochdruck. Der vollständige Kode enthält weitere Angaben.","en":"This category refers to primary high blood pressure. The complete code contains additional information.","source":SOURCE+"block-i10-i15.htm"},
    "E11":{"de":"Diese Kategorie bezeichnet Typ-2-Diabetes. Der vollständige Kode kann zusätzliche Angaben enthalten.","en":"This category refers to type 2 diabetes. The complete code can contain additional information.","source":SOURCE+"block-e10-e14.htm"},
    "J45":{"de":"Diese Kategorie bezeichnet Asthma. Weitere Stellen des Kodes geben zusätzliche Informationen an.","en":"This category refers to asthma. Additional code characters provide more information.","source":SOURCE+"block-j40-j47.htm"},
}
def run(payload):
    code=str(payload.get("code","")).strip().upper()
    language=payload.get("language","de")
    if language not in {"de","en"}: raise ValueError("Choose de or en")
    if code not in GLOSSARY:
        return {"status":"abstain","code":code,"version":"ICD-10-GM 2026","reason":"Unsupported exact category; detailed codes are not implemented."}
    record=GLOSSARY[code]
    result={"status":"category_explained","code":code,"language":language,"version":"ICD-10-GM 2026","explanation":record[language],"source":record["source"],"qualification":"Category explanation only; not a diagnosis."}
    if payload.get("use_local_model") is True:
        prompt="Paraphrase this bounded category explanation in language "+language+". Do not add a diagnosis, prognosis, treatment, or facts. "+json.dumps(result,ensure_ascii=False)
        result["unverified_model_draft"]=complete(prompt)
    return result
