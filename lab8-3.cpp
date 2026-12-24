
#include <iostream>
#include "math_utils.h"

int main() {
    // Проверка функции gcd()
    std::cout << "НОД(48, 18) = " << gcd(48, 18) << "\n";

    // Проверка функции lcm()
    std::cout << "НОК(4, 6) = " << lcm(4, 6) << "\n";

    // Проверка функции isPerfect()
    std::cout << "Число 28 совершенное? "
              << (isPerfect(28) ? "Да" : "Нет") << "\n";

    return 0;
}
