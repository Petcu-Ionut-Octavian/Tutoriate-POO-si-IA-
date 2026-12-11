#include <exception>
#include <iostream>
#include <stdexcept>
#include <string>

/*========================================================
  EXEMPLUL 1 - EXCEPȚIE DE TIP INT
========================================================*/

void ex1_throw_int() {

    try {

        // Ce se afișează?

        throw 10;
    }
    catch (int x) {

        std::cout
            << "Prins: "
            << x
            << '\n';
    }
}

// ex1_throw_int();


/*========================================================
  EXEMPLUL 2 - EXCEPȚIE DE TIP DOUBLE
========================================================*/

void ex2_throw_double() {

    try {

        // Ce tip este aruncat?

        throw 3.14;
    }
    catch (double x) {

        std::cout
            << "Prins: "
            << x
            << '\n';
    }
}

// ex2_throw_double();


/*========================================================
  EXEMPLUL 3 - EXCEPȚIE DE TIP const char*
========================================================*/

void ex3_throw_char_ptr() {

    try {

        throw "Fisier inexistent";
    }
    catch (const char* mesaj) {

        std::cout
            << mesaj
            << '\n';
    }
}

// ex3_throw_char_ptr();


/*========================================================
  EXEMPLUL 4 - STRING
========================================================*/

void ex4_throw_string() {

    try {

        throw std::string(
            "Parola invalida"
        );
    }
    catch (
        const std::string& mesaj
    ) {

        std::cout
            << mesaj
            << '\n';
    }
}

// ex4_throw_string();


/*========================================================
  EXEMPLUL 5 - EXECUȚIA TRY-CATCH
========================================================*/

void ex5_flux_executie() {

    try {

        std::cout << "A\n";

        throw 10;

        // Se execută?
        std::cout << "B\n";
    }
    catch (int) {

        std::cout << "C\n";
    }

    std::cout << "D\n";
}

/*
Întrebare:
Ce se afișează?

Răspuns:
A
C
D
*/

// ex5_flux_executie();


/*========================================================
  EXEMPLUL 6 - TIP GREȘIT
========================================================*/

void ex6_tip_gresit() {

    try {

        throw 10;
    }

    // Prinde excepția?
    catch (double) {

        std::cout
            << "Prinsa\n";
    }
}

/*
Întrebare:
Există catch compatibil?
*/

// ex6_tip_gresit();


/*========================================================
  EXEMPLUL 7 - runtime_error
========================================================*/

void ex7_runtime_error() {

    try {

        throw std::runtime_error(
            "Conexiune esuata"
        );
    }
    catch (
        const std::runtime_error& e
    ) {

        std::cout
            << e.what()
            << '\n';
    }
}

// ex7_runtime_error();


/*========================================================
  EXEMPLUL 8 - logic_error
========================================================*/

void ex8_logic_error() {

    try {

        throw std::logic_error(
            "Index invalid"
        );
    }
    catch (
        const std::logic_error& e
    ) {

        std::cout
            << e.what()
            << '\n';
    }
}

// ex8_logic_error();


/*========================================================
  EXEMPLUL 9 - PROPAGARE
========================================================*/

void f9() {

    // Cine prinde excepția?

    throw 10;
}

void g9() {

    f9();
}

void ex9_propagare() {

    try {

        g9();
    }
    catch (int x) {

        std::cout
            << "Prins in ex9: "
            << x
            << '\n';
    }
}

// ex9_propagare();


/*========================================================
  EXEMPLUL 10 - PROPAGARE PE MAI MULTE NIVELE
========================================================*/

void f10() {

    throw std::runtime_error(
        "Eroare"
    );
}

void g10() {

    f10();
}

void h10() {

    g10();
}

void ex10_propagare_lant() {

    try {

        h10();
    }
    catch (
        const std::runtime_error& e
    ) {

        std::cout
            << e.what()
            << '\n';
    }
}

// ex10_propagare_lant();


/*========================================================
  EXEMPLUL 11 - EXCEPȚIE NETRATATĂ
========================================================*/

void ex11_netratata() {

    throw 10;
}

/*
Întrebare:
Ce se întâmplă dacă
apelăm funcția?

Programul se oprește.
*/

// ex11_netratata();


/*========================================================
  EXEMPLUL 12 - MAI MULTE CATCH-URI
========================================================*/

void ex12_multiple_catch() {

    try {

        throw std::string(
            "Salut"
        );
    }
    catch (int) {

        std::cout
            << "int\n";
    }
    catch (double) {

        std::cout
            << "double\n";
    }
    catch (
        const std::string&
    ) {

        std::cout
            << "string\n";
    }
}

/*
Întrebare:
Care catch se execută?
*/

// ex12_multiple_catch();


/*========================================================
  EXEMPLUL 13 - VALIDAREA INPUT-ULUI
========================================================*/

void ex13_input_invalid() {

    int varsta = -5;

    try {

        if (varsta < 0) {

            throw std::runtime_error(
                "Varsta invalida"
            );
        }

        std::cout
            << "OK\n";
    }
    catch (
        const std::runtime_error& e
    ) {

        std::cout
            << e.what()
            << '\n';
    }
}

// ex13_input_invalid();


/*========================================================
  EXEMPLUL 14 - DIVIZARE
========================================================*/

double imparte(
    double a,
    double b
) {

    if (b == 0) {

        throw std::runtime_error(
            "Impartire la zero"
        );
    }

    return a / b;
}

void ex14_divizare() {

    try {

        std::cout
            << imparte(10, 0)
            << '\n';
    }
    catch (
        const std::runtime_error& e
    ) {

        std::cout
            << e.what()
            << '\n';
    }
}

// ex14_divizare();


/*========================================================
  EXEMPLUL 15 - MOȘTENIREA EXCEPȚIILOR
========================================================*/

class NetworkException {
};

class TimeoutException
    : public NetworkException {
};

void ex15_mostenire_exceptii() {

    try {

        throw TimeoutException();
    }
    catch (
        const TimeoutException& e
    ) {

        std::cout
            << "Timeout\n";
    }
    catch (
        const NetworkException& e
    ) {

        std::cout
            << "Network\n";
    }
}

// ex15_mostenire_exceptii();


/*========================================================
  EXEMPLUL 16 - ORDINEA CATCH-URILOR
========================================================*/

class AuthException {
};

class PasswordException
    : public AuthException {
};

void ex16_ordinea_catchurilor() {

    try {

        throw PasswordException();
    }
    catch (
        const AuthException& e
    ) {

        std::cout
            << "Auth\n";
    }
    catch (
        const PasswordException& e
    ) {

        std::cout
            << "Password\n";
    }
}

/*
Întrebare:
Ce se afișează?

Răspuns:
Auth
*/

// ex16_ordinea_catchurilor();


/*========================================================
  EXEMPLUL 17 - CONVERSIE INT -> FLOAT ?
========================================================*/

void ex17_int_float() {

    try {

        throw 42;
    }
    catch (float x) {

        std::cout
            << "float\n";
    }
    catch (int x) {

        std::cout
            << "int\n";
    }
}

// ex17_int_float();


/*========================================================
  EXEMPLUL 18 - CONVERSIE CHAR -> INT ?
========================================================*/

void ex18_char_int() {

    try {

        throw 'X';
    }
    catch (int x) {

        std::cout
            << "int\n";
    }
    catch (char x) {

        std::cout
            << "char\n";
    }
}

// ex18_char_int();


/*========================================================
  EXEMPLUL 19 - DERIVATĂ PRINSĂ CA BAZĂ
========================================================*/

class InputException {
};

class InvalidEmailException
    : public InputException {
};

void ex19_prinsa_ca_baza() {

    try {

        throw InvalidEmailException();
    }
    catch (
        const InputException& e
    ) {

        std::cout
            << "InputException\n";
    }
}

// ex19_prinsa_ca_baza();


/*========================================================
  EXEMPLUL 20 - EXCEPTION STANDARD
========================================================*/

void ex20_exception() {

    try {

        throw std::runtime_error(
            "Database timeout"
        );
    }
    catch (
        const std::exception& e
    ) {

        std::cout
            << e.what()
            << '\n';
    }
}

// ex20_exception();


/*========================================================
  MAIN
========================================================*/

int main() {

    // ex1_throw_int();

    // ex2_throw_double();

    // ex3_throw_char_ptr();

    // ex4_throw_string();

    // ex5_flux_executie();

    // ex6_tip_gresit();

    // ex7_runtime_error();

    // ex8_logic_error();

    // ex9_propagare();

    // ex10_propagare_lant();

    // ex11_netratata();

    // ex12_multiple_catch();

    // ex13_input_invalid();

    // ex14_divizare();

    // ex15_mostenire_exceptii();

    // ex16_ordinea_catchurilor();

    // ex17_int_float();

    // ex18_char_int();

    // ex19_prinsa_ca_baza();

    // ex20_exception();

    return 0;
}