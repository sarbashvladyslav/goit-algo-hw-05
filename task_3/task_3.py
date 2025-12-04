from timeit import timeit

def compute_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps

def kmp_search(main_string, pattern):
    M = len(pattern)
    N = len(main_string)

    lps = compute_lps(pattern)

    i = j = 0

    while i < N:
        if pattern[j] == main_string[i]:
            i += 1
            j += 1
        elif j != 0:
            j = lps[j - 1]
        else:
            i += 1

        if j == M:
            return i - j

    return -1  # якщо підрядок не знайдено

def build_shift_table(pattern):
  """Створити таблицю зсувів для алгоритму Боєра-Мура."""
  table = {}
  length = len(pattern)
  # Для кожного символу в підрядку встановлюємо зсув рівний довжині підрядка
  for index, char in enumerate(pattern[:-1]):
    table[char] = length - index - 1
  # Якщо символу немає в таблиці, зсув буде дорівнювати довжині підрядка
  table.setdefault(pattern[-1], length)
  return table

def boyer_moore_search(text, pattern):
  # Створюємо таблицю зсувів для патерну (підрядка)
  shift_table = build_shift_table(pattern)
  i = 0 # Ініціалізуємо початковий індекс для основного тексту

  # Проходимо по основному тексту, порівнюючи з підрядком
  while i <= len(text) - len(pattern):
    j = len(pattern) - 1 # Починаємо з кінця підрядка

    # Порівнюємо символи від кінця підрядка до його початку
    while j >= 0 and text[i + j] == pattern[j]:
      j -= 1 # Зсуваємось до початку підрядка

    # Якщо весь підрядок збігається, повертаємо його позицію в тексті
    if j < 0:
      return i # Підрядок знайдено

    # Зсуваємо індекс i на основі таблиці зсувів
    # Це дозволяє "перестрибувати" над неспівпадаючими частинами тексту
    i += shift_table.get(text[i + len(pattern) - 1], len(pattern))

  # Якщо підрядок не знайдено, повертаємо -1
  return -1

def polynomial_hash(s, base=256, modulus=101):
    """
    Повертає поліноміальний хеш рядка s.
    """
    n = len(s)
    hash_value = 0
    for i, char in enumerate(s):
        power_of_base = pow(base, n - i - 1) % modulus
        hash_value = (hash_value + ord(char) * power_of_base) % modulus
    return hash_value

def rabin_karp_search(main_string, substring):
    # Довжини основного рядка та підрядка пошуку
    substring_length = len(substring)
    main_string_length = len(main_string)
    
    # Базове число для хешування та модуль
    base = 256 
    modulus = 101  
    
    # Хеш-значення для підрядка пошуку та поточного відрізка в основному рядку
    substring_hash = polynomial_hash(substring, base, modulus)
    current_slice_hash = polynomial_hash(main_string[:substring_length], base, modulus)
    
    # Попереднє значення для перерахунку хешу
    h_multiplier = pow(base, substring_length - 1) % modulus
    
    # Проходимо крізь основний рядок
    for i in range(main_string_length - substring_length + 1):
        if substring_hash == current_slice_hash:
            if main_string[i:i+substring_length] == substring:
                return i

        if i < main_string_length - substring_length:
            current_slice_hash = (current_slice_hash - ord(main_string[i]) * h_multiplier) % modulus
            current_slice_hash = (current_slice_hash * base + ord(main_string[i + substring_length])) % modulus
            if current_slice_hash < 0:
                current_slice_hash += modulus

    return -1

# Функції для тестування алгоритмів пошуку підрядка

def algorithm_test(path, pattern, func, numbers):
    def alg():
        with open(path, "r", encoding="utf-8") as file:
            article = file.read() 
        func(article, pattern)

    return timeit(alg, number=numbers)

def kmp_test():
    kmp_test_article_1_exists_10 = algorithm_test("task_3\\text\\article_1.txt", "Такий пошук вимагає відсортованої колекції", kmp_search, 10)
    kmp_test_article_1_not_exists_10 = algorithm_test("task_3\\text\\article_1.txt", "I am Ironman!", kmp_search, 10)
    kmp_test_article_2_exists_10 = algorithm_test("task_3\\text\\article_1.txt", "AMD Ryzen 5 3600", kmp_search, 10)
    kmp_test_article_2_not_exists_10 = algorithm_test("task_3\\text\\article_1.txt", "I am Ironman!", kmp_search, 10)
    print(f"KMP test article 1 exists 10 times: {kmp_test_article_1_exists_10}")
    print(f"KMP test article 1 not exists 10 times: {kmp_test_article_1_not_exists_10}")
    print(f"KMP test article 2 exists 10 times: {kmp_test_article_2_exists_10}")
    print(f"KMP test article 2 not exists 10 times: {kmp_test_article_2_not_exists_10}")
    kmp_test_article_1_exists_100 = algorithm_test("task_3\\text\\article_1.txt", "Такий пошук вимагає відсортованої колекції", kmp_search, 100)
    kmp_test_article_1_not_exists_100 = algorithm_test("task_3\\text\\article_1.txt", "I am Ironman!", kmp_search, 100)
    kmp_test_article_2_exists_100 = algorithm_test("task_3\\text\\article_1.txt", "AMD Ryzen 5 3600", kmp_search, 100)
    kmp_test_article_2_not_exists_100 = algorithm_test("task_3\\text\\article_1.txt", "I am Ironman!", kmp_search, 100)
    print(f"KMP test article 1 exists 100 times: {kmp_test_article_1_exists_100}")
    print(f"KMP test article 1 not exists 100 times: {kmp_test_article_1_not_exists_100}")
    print(f"KMP test article 2 exists 100 times: {kmp_test_article_2_exists_100}")
    print(f"KMP test article 2 not exists 100 times: {kmp_test_article_2_not_exists_100}")
    kmp_test_article_1_exists_1000 = algorithm_test("task_3\\text\\article_1.txt", "Такий пошук вимагає відсортованої колекції", kmp_search, 1000)
    kmp_test_article_1_not_exists_1000 = algorithm_test("task_3\\text\\article_1.txt", "I am Ironman!", kmp_search, 1000)
    kmp_test_article_2_exists_1000 = algorithm_test("task_3\\text\\article_1.txt", "AMD Ryzen 5 3600", kmp_search, 1000)
    kmp_test_article_2_not_exists_1000 = algorithm_test("task_3\\text\\article_1.txt", "I am Ironman!", kmp_search, 1000)
    print(f"KMP test article 1 exists 1000 times: {kmp_test_article_1_exists_1000}")
    print(f"KMP test article 1 not exists 1000 times: {kmp_test_article_1_not_exists_1000}")
    print(f"KMP test article 2 exists 1000 times: {kmp_test_article_2_exists_1000}")
    print(f"KMP test article 2 not exists 1000 times: {kmp_test_article_2_not_exists_1000}")

def boyer_moore_test():
    boyer_moore_test_article_1_exists_10 = algorithm_test("task_3\\text\\article_1.txt", "Такий пошук вимагає відсортованої колекції", boyer_moore_search, 10)
    boyer_moore_test_article_1_not_exists_10 = algorithm_test("task_3\\text\\article_1.txt", "I am Ironman!", boyer_moore_search, 10)
    boyer_moore_test_article_2_exists_10 = algorithm_test("task_3\\text\\article_1.txt", "AMD Ryzen 5 3600", boyer_moore_search, 10)
    boyer_moore_test_article_2_not_exists_10 = algorithm_test("task_3\\text\\article_1.txt", "I am Ironman!", boyer_moore_search, 10)
    print(f"Boyer-Moore test article 1 exists 10 times: {boyer_moore_test_article_1_exists_10}")
    print(f"Boyer-Moore test article 1 not exists 10 times: {boyer_moore_test_article_1_not_exists_10}")
    print(f"Boyer-Moore test article 2 exists 10 times: {boyer_moore_test_article_2_exists_10}")
    print(f"Boyer-Moore test article 2 not exists 10 times: {boyer_moore_test_article_2_not_exists_10}")
    boyer_moore_test_article_1_exists_100 = algorithm_test("task_3\\text\\article_1.txt", "Такий пошук вимагає відсортованої колекції", boyer_moore_search, 100)
    boyer_moore_test_article_1_not_exists_100 = algorithm_test("task_3\\text\\article_1.txt", "I am Ironman!", boyer_moore_search, 100)
    boyer_moore_test_article_2_exists_100 = algorithm_test("task_3\\text\\article_1.txt", "AMD Ryzen 5 3600", boyer_moore_search, 100)
    boyer_moore_test_article_2_not_exists_100 = algorithm_test("task_3\\text\\article_1.txt", "I am Ironman!", boyer_moore_search, 100)
    print(f"Boyer-Moore test article 1 exists 100 times: {boyer_moore_test_article_1_exists_100}")
    print(f"Boyer-Moore test article 1 not exists 100 times: {boyer_moore_test_article_1_not_exists_100}")
    print(f"Boyer-Moore test article 2 exists 100 times: {boyer_moore_test_article_2_exists_100}")
    print(f"Boyer-Moore test article 2 not exists 100 times: {boyer_moore_test_article_2_not_exists_100}")
    boyer_moore_test_article_1_exists_1000 = algorithm_test("task_3\\text\\article_1.txt", "Такий пошук вимагає відсортованої колекції", boyer_moore_search, 1000)
    boyer_moore_test_article_1_not_exists_1000 = algorithm_test("task_3\\text\\article_1.txt", "I am Ironman!", boyer_moore_search, 1000)
    boyer_moore_test_article_2_exists_1000 = algorithm_test("task_3\\text\\article_1.txt", "AMD Ryzen 5 3600", boyer_moore_search, 1000)
    boyer_moore_test_article_2_not_exists_1000 = algorithm_test("task_3\\text\\article_1.txt", "I am Ironman!", boyer_moore_search, 1000)
    print(f"Boyer-Moore test article 1 exists 1000 times: {boyer_moore_test_article_1_exists_1000}")
    print(f"Boyer-Moore test article 1 not exists 1000 times: {boyer_moore_test_article_1_not_exists_1000}")
    print(f"Boyer-Moore test article 2 exists 1000 times: {boyer_moore_test_article_2_exists_1000}")
    print(f"Boyer-Moore test article 2 not exists 1000 times: {boyer_moore_test_article_2_not_exists_1000}")

def rabin_karp_test():
    rabin_karp_test_article_1_exists_10 = algorithm_test("task_3\\text\\article_1.txt", "Такий пошук вимагає відсортованої колекції", rabin_karp_search, 10)
    rabin_karp_test_article_1_not_exists_10 = algorithm_test("task_3\\text\\article_1.txt", "I am Ironman!", rabin_karp_search, 10)
    rabin_karp_test_article_2_exists_10 = algorithm_test("task_3\\text\\article_1.txt", "AMD Ryzen 5 3600", rabin_karp_search, 10)
    rabin_karp_test_article_2_not_exists_10 = algorithm_test("task_3\\text\\article_1.txt", "I am Ironman!", rabin_karp_search, 10)
    print(f"Rabin-Karp test article 1 exists 10 times: {rabin_karp_test_article_1_exists_10}")
    print(f"Rabin-Karp test article 1 not exists 10 times: {rabin_karp_test_article_1_not_exists_10}")
    print(f"Rabin-Karp test article 2 exists 10 times: {rabin_karp_test_article_2_exists_10}")
    print(f"Rabin-Karp test article 2 not exists 10 times: {rabin_karp_test_article_2_not_exists_10}")
    rabin_karp_test_article_1_exists_100 = algorithm_test("task_3\\text\\article_1.txt", "Такий пошук вимагає відсортованої колекції", rabin_karp_search, 100)
    rabin_karp_test_article_1_not_exists_100 = algorithm_test("task_3\\text\\article_1.txt", "I am Ironman!", rabin_karp_search, 100)
    rabin_karp_test_article_2_exists_100 = algorithm_test("task_3\\text\\article_1.txt", "AMD Ryzen 5 3600", rabin_karp_search, 100)
    rabin_karp_test_article_2_not_exists_100 = algorithm_test("task_3\\text\\article_1.txt", "I am Ironman!", rabin_karp_search, 100)
    print(f"Rabin-Karp test article 1 exists 100 times: {rabin_karp_test_article_1_exists_100}")
    print(f"Rabin-Karp test article 1 not exists 100 times: {rabin_karp_test_article_1_not_exists_100}")
    print(f"Rabin-Karp test article 2 exists 100 times: {rabin_karp_test_article_2_exists_100}")
    print(f"Rabin-Karp test article 2 not exists 100 times: {rabin_karp_test_article_2_not_exists_100}")
    rabin_karp_test_article_1_exists_1000 = algorithm_test("task_3\\text\\article_1.txt", "Такий пошук вимагає відсортованої колекції", rabin_karp_search, 1000)
    rabin_karp_test_article_1_not_exists_1000 = algorithm_test("task_3\\text\\article_1.txt", "I am Ironman!", rabin_karp_search, 1000)
    rabin_karp_test_article_2_exists_1000 = algorithm_test("task_3\\text\\article_1.txt", "AMD Ryzen 5 3600", rabin_karp_search, 1000)
    rabin_karp_test_article_2_not_exists_1000 = algorithm_test("task_3\\text\\article_1.txt", "I am Ironman!", rabin_karp_search, 1000)
    print(f"Rabin-Karp test article 1 exists 1000 times: {rabin_karp_test_article_1_exists_1000}")
    print(f"Rabin-Karp test article 1 not exists 1000 times: {rabin_karp_test_article_1_not_exists_1000}")
    print(f"Rabin-Karp test article 2 exists 1000 times: {rabin_karp_test_article_2_exists_1000}")
    print(f"Rabin-Karp test article 2 not exists 1000 times: {rabin_karp_test_article_2_not_exists_1000}")

def main():
    kmp_test()
    boyer_moore_test()
    rabin_karp_test()

main()