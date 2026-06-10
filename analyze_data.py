import csv
from collections import Counter

def clean_rating(val):
    if not val: return None
    try:
        return int(val[0])
    except:
        return None

def analyze_csv(file_path):
    with open(file_path, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        
    headers = reader.fieldnames
    importance_cols = [c for c in headers if 'Q3.' in c]
    sufficiency_cols = [c for c in headers if 'Q4.' in c]
    
    stats = {}
    all_imp_means = []
    all_suf_means = []
    
    # Gap Analysis
    for imp_col, suf_col in zip(importance_cols, sufficiency_cols):
        name = imp_col.split('[')[1].split(']')[0]
        imp_vals = [clean_rating(r[imp_col]) for r in rows if clean_rating(r[imp_col]) is not None]
        suf_vals = [clean_rating(r[suf_col]) for r in rows if clean_rating(r[suf_col]) is not None]
        
        avg_imp = sum(imp_vals)/len(imp_vals) if imp_vals else 0
        avg_suf = sum(suf_vals)/len(suf_vals) if suf_vals else 0
        
        stats[name] = {
            'Importance': avg_imp,
            'Sufficiency': avg_suf,
            'Gap': avg_imp - avg_suf
        }
        all_imp_means.append(avg_imp)
        all_suf_means.append(avg_suf)
        
    # IPA Thresholds (Mean of Means)
    threshold_imp = sum(all_imp_means) / len(all_imp_means)
    threshold_suf = sum(all_suf_means) / len(all_suf_means)
    
    ipa = {
        'Concentrate Here': [],
        'Keep Up the Good Work': [],
        'Low Priority': [],
        'Possible Overkill': []
    }
    
    for name, s in stats.items():
        if s['Importance'] >= threshold_imp:
            if s['Sufficiency'] >= threshold_suf:
                ipa['Keep Up the Good Work'].append(name)
            else:
                ipa['Concentrate Here'].append(name)
        else:
            if s['Sufficiency'] >= threshold_suf:
                ipa['Possible Overkill'].append(name)
            else:
                ipa['Low Priority'].append(name)
                
    return stats, ipa, threshold_imp, threshold_suf

if __name__ == "__main__":
    stats, ipa, t_imp, t_suf = analyze_csv('homepage_ux.csv')
    print(f"Thresholds - Imp: {t_imp:.2f}, Suf: {t_suf:.2f}\n")
    for category, items in ipa.items():
        print(f"--- {category} ---")
        for item in items:
            s = stats[item]
            print(f"{item:50} | Imp: {s['Importance']:.2f} | Suf: {s['Sufficiency']:.2f}")
        print()
