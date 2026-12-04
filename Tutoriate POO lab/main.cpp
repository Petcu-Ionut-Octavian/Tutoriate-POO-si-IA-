/*========================================================
  EXEMPLU - OPERATORI DIFERIȚI PENTRU CLASA STUDENT
========================================================*/

#include <iostream>
#include <vector>
#include <string>
#include <utility>

class Student {

private:

    std::string nume;
    std::vector<int> note;
    double alocatie;

public:

    explicit Student(
        std::string nume,
        double alocatie = 0
    )
        : nume(std::move(nume)),
          alocatie(alocatie) {
    }

    /*----------------------------------
      Student + string
      concatenează numele
    ----------------------------------*/

    Student operator+(
        const std::string& text
    ) const {

        Student copie(*this);

        copie.nume += " ";
        copie.nume += text;

        return copie;
    }

    /*----------------------------------
      Student + int
      adaugă o notă în catalog
    ----------------------------------*/

    Student operator+(
        int nota
    ) const {

        Student copie(*this);

        copie.note.push_back(nota);

        return copie;
    }

    /*----------------------------------
      Student + double
      mărește alocația
    ----------------------------------*/

    Student operator+(
        double suma
    ) const {

        Student copie(*this);

        copie.alocatie += suma;

        return copie;
    }

    friend std::ostream&
    operator<<(
        std::ostream& out,
        const Student& s
    ) {

        out
            << "Nume: "
            << s.nume
            << '\n';

        out
            << "Alocatie: "
            << s.alocatie
            << '\n';

        out
            << "Note: ";

        for (int nota : s.note) {

            out
                << nota
                << ' ';
        }

        out
            << '\n';

        return out;
    }
};

void ex_student_operator_overloading() {

    Student s(
        R"(Ionel)",
        1000
    );

    s = s + std::string("Petrache");

    s = s + 10;

    s = s + 9;

    s = s + 8;

    s = s + 250.5;

    std::cout
        << s;
}


int main() {

    ex_student_operator_overloading();

    return 0;
}

