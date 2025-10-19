import time
import timeit

COINS = [50, 25, 10, 5, 2, 1]

def find_coins_greedy(amount):
    """
    Видає решту за допомогою жадібного алгоритму.
    """
    result = {}
    
    for coin in COINS:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= coin * count
            
    return result

def find_min_coins(amount):
    """
    Видає решту за допомогою динамічного програмування.
    """
    coins = sorted(COINS) # Для ДП краще мати відсортований за зростанням список
    # min_coins[i] зберігатиме мінімальну кількість монет для суми i
    min_coins = [float('inf')] * (amount + 1)
    min_coins[0] = 0
    
    # coin_used[i] зберігатиме останню монету, використану для досягнення суми i
    coin_used = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin:
                if min_coins[i - coin] + 1 < min_coins[i]:
                    min_coins[i] = min_coins[i - coin] + 1
                    coin_used[i] = coin

    # Якщо для суми amount неможливо знайти рішення
    if min_coins[amount] == float('inf'):
        return {}

    # Відновлення набору монет
    result = {}
    current_amount = amount
    while current_amount > 0:
        coin = coin_used[current_amount]
        result[coin] = result.get(coin, 0) + 1
        current_amount -= coin
        
    return result

def main():
    # Приклад використання
    amount_to_change = 113
    print(f"Сума для видачі решти: {amount_to_change}")
    print("Жадібний алгоритм:", find_coins_greedy(amount_to_change))
    print("Динамічне програмування:", find_min_coins(amount_to_change))

    # Порівняння для великої суми
    large_amount = 123456
    print(f"\nПорівняння для великої суми: {large_amount}")

    print("\nТочне вимірювання часу за допомогою timeit:")
    
    # Для жадібного алгоритму можна використовувати багато запусків, оскільки він дуже швидкий
    number_of_runs = 100000
    greedy_time = timeit.timeit(lambda: find_coins_greedy(large_amount), number=number_of_runs)
    print(f"Жадібний алгоритм ({number_of_runs} запусків): {greedy_time:.6f} секунд")
    print(f"  Середній час на один запуск: {greedy_time / number_of_runs:.9f} секунд")

    # Для динамічного програмування кількість запусків менша через його складність
    number_of_runs_dp = 100
    dp_time = timeit.timeit(lambda: find_min_coins(large_amount), number=number_of_runs_dp)
    print(f"Динамічне програмування ({number_of_runs_dp} запусків): {dp_time:.6f} секунд")
    print(f"  Середній час на один запуск: {dp_time / number_of_runs_dp:.6f} секунд")


if __name__ == '__main__':
    main()
