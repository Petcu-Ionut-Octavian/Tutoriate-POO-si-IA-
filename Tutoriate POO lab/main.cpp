#include <iostream>
#include <string>
#include <vector>
#include <algorithm>
#include <functional>
#include <utility>
#include <limits>

/*========================================================
  EXEMPLUL 1 - FUNCTION TEMPLATE
========================================================*/

template<typename T>
T maxim(T a, T b) {
    return a > b ? a : b;
}

void ex1_function_template() {

    std::cout << maxim(10, 20) << '\n';
    std::cout << maxim(3.5, 2.1) << '\n';

    // Intrebari:
    // 1. Ce tip are T la fiecare apel?
    // 2. Ce se intampla daca apelam maxim(3, 4.5)?
    // 3. Cum putem specifica explicit tipul T?
}

// ex1_function_template();


/*========================================================
  EXEMPLUL 2 - TEMPLATE CU MAI MULTI PARAMETRI
========================================================*/

template<typename T, typename U>
void afiseaza_pereche(T a, U b) {
    std::cout << a << " | " << b << '\n';
}

void ex2_template_doua_tipuri() {

    afiseaza_pereche(10, 3.14);
    afiseaza_pereche(std::string("Ion"), 10);
    afiseaza_pereche('A', true);

    // Intrebari:
    // 1. Trebuie ca T si U sa fie acelasi tip?
    // 2. Cate instante ale functiei genereaza compilatorul?
}

// ex2_template_doua_tipuri();


/*========================================================
  EXEMPLUL 3 - CLASS TEMPLATE
========================================================*/

template<typename T>
class Cutie {
private:
    T valoare;

public:
    explicit Cutie(T v)
        : valoare(std::move(v)) {
    }

    const T& getValoare() const {
        return valoare;
    }

    void setValoare(T v) {
        valoare = std::move(v);
    }
};

void ex3_class_template() {

    Cutie<int> c1(10);
    Cutie<std::string> c2("Salut");

    std::cout << c1.getValoare() << '\n';
    std::cout << c2.getValoare() << '\n';

    c1.setValoare(25);

    std::cout << c1.getValoare() << '\n';

    // Intrebari:
    // 1. Cutie<int> si Cutie<string> sunt acelasi tip?
    // 2. De ce folosim typename T?
    // 3. Ce rol are std::move?
}

// ex3_class_template();


/*========================================================
  EXEMPLUL 4 - SPECIALIZAREA TEMPLATE-URILOR
========================================================*/

template<typename T>
struct Afisare {
    static void print(const T& valoare) {
        std::cout << valoare << '\n';
    }
};

template<>
struct Afisare<bool> {
    static void print(bool valoare) {
        std::cout
            << (valoare ? "Adevarat" : "Fals")
            << '\n';
    }
};

void ex4_specializare() {

    Afisare<int>::print(10);
    Afisare<double>::print(3.14);
    Afisare<bool>::print(true);

    // Intrebari:
    // 1. De ce bool are un comportament diferit?
    // 2. Ce inseamna template<>?
    // 3. Ce se intampla daca eliminam specializarea?
}

// ex4_specializare();


/*========================================================
  EXEMPLUL 5 - TEMPLATE SI MOSTENIRE
========================================================*/

template<typename T>
class Container {
protected:
    T valoare;

public:
    explicit Container(T v)
        : valoare(std::move(v)) {
    }
};

template<typename T>
class ContainerAfisabil : public Container<T> {
public:
    explicit ContainerAfisabil(T v)
        : Container<T>(std::move(v)) {
    }

    void afiseaza() const {
        std::cout << this->valoare << '\n';
    }
};

void ex5_template_mostenire() {

    ContainerAfisabil<int> a(100);
    ContainerAfisabil<std::string> b("POO");

    a.afiseaza();
    b.afiseaza();

    // Intrebari:
    // 1. De ce scriem Container<T> la mostenire?
    // 2. De ce folosim this->valoare?
    // 3. Putem mosteni Container<int> intr-o clasa obisnuita?
}

// ex5_template_mostenire();


/*========================================================
  EXEMPLUL 6 - POLIMORFISM STATIC VS DINAMIC
========================================================*/

template<typename T>
void descrie(const T& valoare) {
    std::cout << "Template: " << valoare << '\n';
}

class Animal {
public:
    virtual void sunet() const {
        std::cout << "Animal\n";
    }

    virtual ~Animal() = default;
};

class Pisica : public Animal {
public:
    void sunet() const override {
        std::cout << "Miau\n";
    }
};

void ex6_polimorfism() {

    descrie(10);
    descrie(3.14);

    Pisica pisica;
    Animal& animal = pisica;

    animal.sunet();

    // Intrebari:
    // 1. Care apeluri sunt rezolvate la compilare?
    // 2. Care apel este rezolvat dinamic?
    // 3. Ce se intampla daca eliminam virtual?
}

// ex6_polimorfism();


/*========================================================
  EXEMPLUL 7 - LAMBDA SIMPLA
========================================================*/

void ex7_lambda_simpla() {

    auto suma = [](int a, int b) {
        return a + b;
    };

    auto patrat = [](int x) {
        return x * x;
    };

    std::cout << suma(3, 5) << '\n';
    std::cout << patrat(6) << '\n';

    // Intrebari:
    // 1. Ce reprezinta []?
    // 2. Ce tip are variabila suma?
    // 3. Este obligatoriu sa specificam tipul returnat?
}

// ex7_lambda_simpla();


/*========================================================
  EXEMPLUL 8 - CAPTURARE PRIN VALOARE [=]
========================================================*/

void ex8_capturare_valoare() {

    int x = 10;
    int y = 20;

    auto f = [=]() {
        std::cout << x + y << '\n';
    };

    x = 100;
    y = 200;

    f();

    std::cout << x + y << '\n';

    // Intrebari:
    // 1. Ce se afiseaza la primul apel?
    // 2. De ce lambda nu vede noile valori?
    // 3. Cand sunt realizate copiile?
}

// ex8_capturare_valoare();


/*========================================================
  EXEMPLUL 9 - CAPTURARE PRIN REFERINTA [&]
========================================================*/

void ex9_capturare_referinta() {

    int x = 10;
    int y = 20;

    auto f = [&]() {
        x += 5;
        y *= 2;
    };

    f();
    f();

    std::cout << x << " " << y << '\n';

    // Intrebari:
    // 1. Ce valori au x si y dupa primul apel?
    // 2. Dar dupa al doilea?
    // 3. De ce modificarile raman vizibile?
}

// ex9_capturare_referinta();


/*========================================================
  EXEMPLUL 10 - CAPTURARE MIXTA
========================================================*/

void ex10_capturare_mixta() {

    int x = 10;
    int y = 20;
    int z = 30;

    auto f = [=, &x]() {
        x += 5;

        std::cout
            << "x = " << x
            << ", y = " << y
            << ", z = " << z
            << '\n';
    };

    y = 100;
    z = 200;

    f();

    // Intrebari:
    // 1. Care variabila este capturata prin referinta?
    // 2. De ce y si z pastreaza valorile initiale?
    // 3. Cum am scrie capturarea folosind [&, y, z]?
}

// ex10_capturare_mixta();


/*========================================================
  EXEMPLUL 11 - MUTABLE
========================================================*/

void ex11_mutable() {

    int x = 10;

    auto f = [x]() mutable {
        x += 5;

        std::cout << x << '\n';
    };

    f();
    f();

    std::cout << "Original: " << x << '\n';

    // Intrebari:
    // 1. Ce se afiseaza la cele doua apeluri?
    // 2. De ce x original ramane 10?
    // 3. Ce eroare apare daca eliminam mutable?
}

// ex11_mutable();


/*========================================================
  EXEMPLUL 12 - LAMBDA CU TIP RETURNAT EXPLICIT
========================================================*/

void ex12_lambda_return() {

    auto impartire = [](double a, double b)
        -> double {

        return a / b;
    };

    std::cout << impartire(10, 4) << '\n';

    // Intrebari:
    // 1. Ce reprezinta -> double?
    // 2. Este obligatoriu aici?
    // 3. Ce se intampla daca parametrii sunt int?
}

// ex12_lambda_return();


/*========================================================
  EXEMPLUL 13 - STD::SORT CU LAMBDA
========================================================*/

void ex13_sort_lambda() {

    std::vector<int> v = {
        7, 2, 9, 4, 1, 6
    };

    std::sort(
        v.begin(),
        v.end(),
        [](int a, int b) {
            return a > b;
        }
    );

    for (int x : v) {
        std::cout << x << ' ';
    }

    std::cout << '\n';

    // Intrebari:
    // 1. De ce sortarea este descrescatoare?
    // 2. Cum modificam lambda pentru ordine crescatoare?
    // 3. Ce reprezinta v.begin() si v.end()?
}

// ex13_sort_lambda();


/*========================================================
  EXEMPLUL 14 - STD::COUNT_IF
========================================================*/

void ex14_count_if() {

    std::vector<int> v = {
        3, 8, 12, 5, 14, 7, 20
    };

    int nr = std::count_if(
        v.begin(),
        v.end(),
        [](int x) {
            return x > 10 && x % 2 == 0;
        }
    );

    std::cout << "Numar elemente: " << nr << '\n';

    // Intrebari:
    // 1. Ce elemente sunt numarate?
    // 2. Ce se intampla daca eliminam x > 10?
    // 3. Cum numaram doar numerele impare?
}

// ex14_count_if();


/*========================================================
  EXEMPLUL 15 - STD::FIND_IF
========================================================*/

void ex15_find_if() {

    std::vector<int> v = {
        3, 7, 12, 5, 18
    };

    auto it = std::find_if(
        v.begin(),
        v.end(),
        [](int x) {
            return x > 10;
        }
    );

    if (it != v.end()) {
        std::cout << "Gasit: " << *it << '\n';
    } else {
        std::cout << "Nu exista\n";
    }

    // Intrebari:
    // 1. De ce rezultatul este 12, nu 18?
    // 2. Ce returneaza find_if?
    // 3. De ce verificam it != v.end()?
}

// ex15_find_if();


/*========================================================
  EXEMPLUL 16 - SORTAREA OBIECTELOR CU LAMBDA
========================================================*/

class Student {
public:
    std::string nume;
    double medie;

    Student(std::string n, double m)
        : nume(std::move(n)), medie(m) {
    }
};

void ex16_sort_studenti() {

    std::vector<Student> studenti = {
        Student("Ion", 8.5),
        Student("Maria", 8.7),
        Student("Andrei", 9.2)
    };

    std::sort(
        studenti.begin(),
        studenti.end(),
        [](const Student& a, const Student& b) {
            return a.medie > b.medie;
        }
    );

    for (const Student& s : studenti) {
        std::cout
            << s.nume << " "
            << s.medie << '\n';
    }

    // Intrebari:
    // 1. De ce transmitem Student prin const referinta?
    // 2. Cum sortam alfabetic dupa nume?
    // 3. Cum sortam crescator dupa medie?
}

// ex16_sort_studenti();


/*========================================================
  EXEMPLUL 17 - LAMBDA TRANSMISA CA PARAMETRU
========================================================*/

template<typename F>
void executa(F functie) {
    functie();
}

void ex17_lambda_parametru() {

    int x = 10;

    executa( [&](){
        x *= 3;
    });

    std::cout << x << '\n';

    // Intrebari:
    // 1. Ce tip reprezinta F?
    // 2. De ce folosim [&]?
    // 3. Ce se intampla daca folosim [=]?
}

// ex17_lambda_parametru();


/*========================================================
  EXEMPLUL 18 - LAMBDA CARE RETURNЕAZA O LAMBDA
========================================================*/

auto creeaza_multiplicator(int factor) {

    return [=](int x) {
        return x * factor;
    };
}

void ex18_lambda_returnata() {

    auto dublu = creeaza_multiplicator(2);
    auto triplu = creeaza_multiplicator(3);

    std::cout << dublu(10) << '\n';
    std::cout << triplu(10) << '\n';

    // Intrebari:
    // 1. Ce returneaza creeaza_multiplicator?
    // 2. De ce capturam factor prin valoare?
    // 3. Ce problema ar aparea daca am captura
    //    factor prin referinta?
}

// ex18_lambda_returnata();








int main() {

    // ex1_function_template();
    // ex2_template_doua_tipuri();
    // ex3_class_template();
    // ex4_specializare();
    // ex5_template_mostenire();
    // ex6_polimorfism();
    // ex7_lambda_simpla();
    // ex8_capturare_valoare();
    // ex9_capturare_referinta();
    // ex10_capturare_mixta();
    // ex11_mutable();
    // ex12_lambda_return();
    // ex13_sort_lambda();
    // ex14_count_if();
    // ex15_find_if();
    // ex16_sort_studenti();
    // ex17_lambda_parametru();
    // ex18_lambda_returnata();

    int optiune;

    while (true) {

        std::cout << "\n========== MENIU TUTORIAT POO ==========\n";
        std::cout << " 1. Function Template\n";
        std::cout << " 2. Template cu doua tipuri\n";
        std::cout << " 3. Class Template\n";
        std::cout << " 4. Specializarea template-urilor\n";
        std::cout << " 5. Template si mostenire\n";
        std::cout << " 6. Polimorfism static vs dinamic\n";
        std::cout << " 7. Lambda simpla\n";
        std::cout << " 8. Capturare prin valoare\n";
        std::cout << " 9. Capturare prin referinta\n";
        std::cout << "10. Capturare mixta\n";
        std::cout << "11. Mutable\n";
        std::cout << "12. Lambda cu tip returnat explicit\n";
        std::cout << "13. Sort cu Lambda\n";
        std::cout << "14. Count_if\n";
        std::cout << "15. Find_if\n";
        std::cout << "16. Sortarea studentilor\n";
        std::cout << "17. Lambda transmisa ca parametru\n";
        std::cout << "18. Lambda care returneaza Lambda\n";
        std::cout << " 0. Iesire\n";
        std::cout << "========================================\n";

        std::cout << "Ce exercitiu vrei sa rulezi: ";

        if (!(std::cin >> optiune)) {
            std::cout << "Introdu un numar valid!\n";

            std::cin.clear();
            std::cin.ignore(
                std::numeric_limits<std::streamsize>::max(),
                '\n'
            );

            continue;
        }

        if (optiune == 0) {
            std::cout << "Program incheiat.\n";
            break;
        }

        std::cout << "\n========== REZULTAT ==========\n\n";

        switch (optiune) {

            case 1:
                ex1_function_template();
                break;

            case 2:
                ex2_template_doua_tipuri();
                break;

            case 3:
                ex3_class_template();
                break;

            case 4:
                ex4_specializare();
                break;

            case 5:
                ex5_template_mostenire();
                break;

            case 6:
                ex6_polimorfism();
                break;

            case 7:
                ex7_lambda_simpla();
                break;

            case 8:
                ex8_capturare_valoare();
                break;

            case 9:
                ex9_capturare_referinta();
                break;

            case 10:
                ex10_capturare_mixta();
                break;

            case 11:
                ex11_mutable();
                break;

            case 12:
                ex12_lambda_return();
                break;

            case 13:
                ex13_sort_lambda();
                break;

            case 14:
                ex14_count_if();
                break;

            case 15:
                ex15_find_if();
                break;

            case 16:
                ex16_sort_studenti();
                break;

            case 17:
                ex17_lambda_parametru();
                break;

            case 18:
                ex18_lambda_returnata();
                break;

            default:
                std::cout << "Exercitiu inexistent!\n";
                break;
        }

        std::cout << "\n==============================\n";
    }

    return 0;
}