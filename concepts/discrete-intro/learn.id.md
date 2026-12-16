# Catatan belajar: Probability

Selaras dengan versi sumber bahasa Inggris 0.1.0 (math.probability.discrete-intro). Dalam percobaan acak diskret, himpunan seluruh hasil yang mungkin disebut ruang sampel (\Omega), dan himpunan bagiannya disebut kejadian (A \subseteq \Omega). Setiap fungsi peluang yang sah mematuhi tiga aksioma Kolmogorov: P(A) \ge 0, P(\Omega) = 1, dan jika A dan B saling lepas (A \cap B = \emptyset), maka P(A \cup B) = P(A) + P(B). Rumus klasik P(A) = |A|/|\Omega| hanya sah apabila seluruh hasil pada ruang sampel berpeluang sama besar.

Jangan tertukar antara saling lepas dan saling bebas: dua kejadian saling lepas tidak mungkin terjadi bersamaan (P(A \cap B) = 0), sedangkan dua kejadian saling bebas tidak saling memengaruhi peluangnya (P(A \cap B) = P(A)P(B)). Karena itu, dua kejadian yang sama-sama mungkin terjadi tidak pernah dapat saling lepas sekaligus saling bebas. Pada contoh hipotetis Teorema Bayes (bukan hasil pemeriksaan nyata) dengan prevalensi awal P(D) = 1\%, sensitivitas P(+ \mid D) = 99\%, dan laju positif palsu P(+ \mid D^c) = 5\%, peluang kondisi D jika hasil uji positif adalah P(D \mid +) = \frac{0{,}99 \times 0{,}01}{0{,}99 \times 0{,}01 + 0{,}05 \times 0{,}99} = 1/6 \approx 16{,}67\%.

Waspadai conjunction fallacy (mengira kejadian gabungan "A dan B" lebih mungkin daripada "A saja") serta jangan menukar P(A \mid B) dengan P(B \mid A).
