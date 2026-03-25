import numpy as np

# 1. Création du tableau
grades = np.array([85, 90, 88, 92, 95, 80, 75, 98, 89, 83])

# 2. Moyenne, médiane, écart type
mean = np.mean(grades)
median = np.median(grades)
std_dev = np.std(grades)

# 3. Max et Min
max_grade = np.max(grades)
min_grade = np.min(grades)

# 4. Trier les notes
sorted_grades = np.sort(grades)

# 5. Indice de la note la plus élevée
max_index = np.argmax(grades)

# 6. Nombre d'étudiants avec note > 90
count_above_90 = np.sum(grades > 90)

# 7. Pourcentage > 90
percent_above_90 = np.mean(grades > 90) * 100

# 8. Pourcentage < 75
percent_below_75 = np.mean(grades < 75) * 100

# 9. Notes > 90
high_performers = grades[grades > 90]

# 10. Notes > 75
passing_grades = grades[grades > 75]

# 11. Affichage des résultats
print("Notes :", grades)
print("Moyenne :", mean)
print("Médiane :", median)
print("Écart type :", std_dev)
print("Max :", max_grade)
print("Min :", min_grade)
print("Notes triées :", sorted_grades)
print("Indice du max :", max_index)
print("Nombre > 90 :", count_above_90)
print("Pourcentage > 90 :", percent_above_90, "%")
print("Pourcentage < 75 :", percent_below_75, "%")
print("High performers :", high_performers)
print("Passing grades :", passing_grades)
