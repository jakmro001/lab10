from pyspark.sql import SparkSession
import os

# ============================================================
# ZADANIE 1: Przygotowanie środowiska
# ============================================================
spark = SparkSession.builder \
    .appName("SparkSQL_Lab10") \
    .master("local[*]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")
print(f"Spark uruchomiony! Wersja: {spark.version}")

# ============================================================
# ZADANIE 1: Wczytanie CSV i zapis do Parquet
# ============================================================
df_sprzedaz = spark.read.csv("data/sprzedaz.csv", header=True, inferSchema=True)
df_produkty = spark.read.csv("data/produkty.csv", header=True, inferSchema=True)

# Zapis do Parquet przez pandas (obejście problemu winutils na Windows)
df_sprzedaz.toPandas().to_parquet("data/sprzedaz.parquet", index=False)
df_produkty.toPandas().to_parquet("data/produkty.parquet", index=False)
print("Dane zapisane do Parquet!")

# Wczytanie z Parquet
df_sprzedaz = spark.read.parquet("data/sprzedaz.parquet")
df_produkty = spark.read.parquet("data/produkty.parquet")

print("\n=== SCHEMAT DANYCH SPRZEDAŻ ===")
df_sprzedaz.printSchema()

print("\n=== PIERWSZE 5 WIERSZY ===")
df_sprzedaz.show(5)

# ============================================================
# ZADANIE 2: Rejestracja jako widok tymczasowy
# ============================================================
df_sprzedaz.createOrReplaceTempView("sprzedaz")
df_produkty.createOrReplaceTempView("produkty")
print("Widoki tymczasowe zarejestrowane!")

print("\n=== SELECT * FROM sprzedaz LIMIT 10 ===")
spark.sql("SELECT * FROM sprzedaz LIMIT 10").show()

# ============================================================
# ZADANIE 3: Zapytania SQL
# ============================================================

# Agregacje
print("\n=== AGREGACJE: Suma i średnia kwota po kategorii ===")
spark.sql("""
    SELECT kategoria,
           COUNT(*) AS liczba_transakcji,
           ROUND(SUM(kwota), 2) AS suma_kwot,
           ROUND(AVG(kwota), 2) AS srednia_kwota
    FROM sprzedaz
    GROUP BY kategoria
    ORDER BY suma_kwot DESC
""").show()

# Grupowanie po regionie i roku
print("\n=== GRUPOWANIE: Sprzedaż po regionie i roku ===")
spark.sql("""
    SELECT region, rok,
           COUNT(*) AS liczba_transakcji,
           ROUND(SUM(kwota), 2) AS suma_kwot
    FROM sprzedaz
    GROUP BY region, rok
    ORDER BY region, rok
""").show()

# Filtrowanie warunkowe
print("\n=== FILTROWANIE: Transakcje > 1000 zł w 2024 roku ===")
wynik_filtr = spark.sql("""
    SELECT *
    FROM sprzedaz
    WHERE kwota > 1000 AND rok = 2024
    ORDER BY kwota DESC
    LIMIT 10
""")
wynik_filtr.show()

# JOIN dwóch widoków
print("\n=== JOIN: Sprzedaż z nazwami produktów ===")
wynik_join = spark.sql("""
    SELECT s.id, p.nazwa_produktu, p.dostawca,
           s.kategoria, s.kwota, s.region, s.rok
    FROM sprzedaz s
    JOIN produkty p ON s.produkt_id = p.produkt_id
    ORDER BY s.kwota DESC
    LIMIT 10
""")
wynik_join.show()

# Zapis wyniku JOIN do CSV przez pandas
wynik_join.toPandas().to_csv("data/output_join.csv", index=False)
print("\nWynik JOIN zapisany do data/output_join.csv!")

spark.stop()
print("Spark zatrzymany!")