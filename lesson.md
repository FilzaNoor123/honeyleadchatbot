# Lessons

## 2026-06-22 — fetch_leads.py improvements

1. **Dedup URL se kiya tha, kaam nahi kiya.**
   - Galti: same khabar alag sources (Biztoc/WWD/Yahoo) se aati hai, har ek ka URL alag hota hai, isliye URL-based dedup ne duplicates nahi rok payi.
   - Fix: normalized title (lowercase + alphanumeric) ko dedup key banaya.
   - Sabaq: dedup ke liye aisi key chuno jo content ko identify kare, identifier ko nahi.

2. **Company extraction regex case-sensitive tha.**
   - Galti: verbs lowercase (`acquires`) match kiye, par titles mein `Acquires` (capital) tha — isliye `company` blank aata raha.
   - Fix: `re.IGNORECASE` ke saath verb dhoonda, uss se pehle ka text company maan liya.
   - Sabaq: real-world text mein casing inconsistent hoti hai — matching case-insensitive rakho.

## 2026-06-22 — fetch_hn_jobs.py

3. **HN search ne purana (2020) thread utha liya.**
   - Galti: `/search` + `query=hiring` relevance pe sort karta hai, isliye ek purana high-rank thread aaya, latest nahi.
   - Fix: `/search_by_date` (newest pehle) + title mein "who is hiring" check.
   - Sabaq: "latest" chahiye to date-sorted endpoint use karo, relevance-sorted nahi. Aur output ki date hamesha verify karo.

## 2026-06-22 — fetch_gdelt.py

4. **GDELT ne 429 (Too Many Requests) diya.**
   - Galti: tezi se kai requests maarin; GDELT burst ko throttle karta hai. Sirf User-Agent header kaafi nahi tha.
   - Fix: script ke andar retry-with-backoff (429 pe 10s, 20s... wait karke retry).
   - Sabaq: rate-limited public APIs ke liye retry/backoff zaroori hai; bahar se sleep chain karne se behtar code mein handle karo.

## 2026-06-22 — enrich_apollo.py

5. **Apollo free plan pe search/enrich API block hai (403).**
   - Galti/seekh: "free credits" hone ka matlab API access nahi. Apollo ka mixed_companies/search aur mixed_people/search free plan pe 403 dete hain — upgrade maangte hain.
   - Sabaq: paid-data providers (Apollo, Crunchbase...) ke "free tier" aksar sirf UI ke liye hote, API gated hota. Code likhne se pehle chhote test se API access verify karo.

6. **Windows console (cp1252) UTF-8 print pe crash karta hai.**
   - Galti: company naam mein ✪ jaisa char tha; print() ne UnicodeEncodeError diya.
   - Fix (test ke liye): PYTHONIOENCODING=utf-8. Behtar: code mein stdout ko utf-8 reconfigure karna.
   - Sabaq: Windows pe console output UTF-8 nahi hota; non-ASCII print karne se pehle dhyan.
