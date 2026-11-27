#include <iostream>
#include <string>
#include <vector>

using namespace std;

// ==========================================
// Singleton: Configuratia globala a companiei
// ==========================================
class ConfigCompanie {
private:
    double bonusPerSubordonat;

    ConfigCompanie() : bonusPerSubordonat(100.0) {}
    ConfigCompanie(const ConfigCompanie&) = delete;
    ConfigCompanie& operator=(const ConfigCompanie&) = delete;

public:
    static ConfigCompanie& getInstance() {
        static ConfigCompanie instance; // se initializeaza o data la primul apel al functiei
        return instance;
    }

    double getBonusPerSubordonat() const { return bonusPerSubordonat; }
    void setBonusPerSubordonat(double valoare) { bonusPerSubordonat = valoare; }
};

// ==========================================
// Ierarhia de clase: Angajat, Programator, Manager
// ==========================================
class Angajat {
protected:
    string nume;
    double salariuBaza;

public:
    Angajat(const string& nume, double salariuBaza)
        : nume(nume), salariuBaza(salariuBaza) {}

    virtual double calculeazaSalariu() const = 0;
    virtual ~Angajat() {}

    const string& getNume() const { return nume; }
};

class Programator : public Angajat {
private:
    double bonusProiect;

public:
    Programator(const string& nume, double salariuBaza, double bonusProiect)
        : Angajat(nume, salariuBaza), bonusProiect(bonusProiect) {}

    double calculeazaSalariu() const override {
        return salariuBaza + bonusProiect;
    }

    void scrieCod() const {
        cout << "  -> " << nume << " scrie cod C++.\n";
    }
};

class Manager : public Angajat {
private:
    int nrSubordonati;

public:
    Manager(const string& nume, double salariuBaza, int nrSubordonati)
        : Angajat(nume, salariuBaza), nrSubordonati(nrSubordonati) {}

    double calculeazaSalariu() const override {
        double bonus = ConfigCompanie::getInstance().getBonusPerSubordonat();
        return salariuBaza + nrSubordonati * bonus;
    }

    void organizeazaSedinta() const {
        cout << "  -> " << nume << " organizeaza o sedinta cu "
             << nrSubordonati << " subordonati.\n";
    }
};

// ==========================================
// Factory: Crearea angajatilor
// ==========================================
class AngajatFactory {
public:
    static Angajat* creeazaProgramator(const string& nume, double salariuBaza, double bonusProiect) {
        return new Programator(nume, salariuBaza, bonusProiect);
    }

    static Angajat* creeazaManager(const string& nume, double salariuBaza, int nrSubordonati) {
        return new Manager(nume, salariuBaza, nrSubordonati);
    }
};

// ==========================================
// Clasa Echipa: Gestioneaza membrii si memoria
// ==========================================
class Echipa {
private:
    string numeEchipa;
    vector<Angajat*> membri;

    Echipa(const Echipa&) = delete;
    Echipa& operator=(const Echipa&) = delete;

public:
    explicit Echipa(const string& numeEchipa) : numeEchipa(numeEchipa) {}

    void adaugaMembru(Angajat* angajat) {
        if (angajat != nullptr) {
            membri.push_back(angajat);
        }
    }

    void afiseazaRaport() const {
        cout << "=== Echipa: " << numeEchipa << " ===\n";
        for (size_t i = 0; i < membri.size(); ++i) {
            cout << membri[i]->getNume()
                 << " | Salariu total: " << membri[i]->calculeazaSalariu() << " RON\n";

            if (Programator* p = dynamic_cast<Programator*>(membri[i])) {
                p->scrieCod();
            } else if (Manager* m = dynamic_cast<Manager*>(membri[i])) {
                m->organizeazaSedinta();
            }
        }
    }

    ~Echipa() {
        for (size_t i = 0; i < membri.size(); ++i) {
            delete membri[i];
        }
        membri.clear();
    }
};

void demoEchipaAvansata() {
    ConfigCompanie::getInstance().setBonusPerSubordonat(150.0);

    Echipa echipaCore("Core Platform");
    echipaCore.adaugaMembru(AngajatFactory::creeazaProgramator("Ana", 6000, 1500));
    echipaCore.adaugaMembru(AngajatFactory::creeazaManager("Mihai", 8000, 4));
    echipaCore.adaugaMembru(AngajatFactory::creeazaProgramator("Elena", 6500, 1200));

    echipaCore.afiseazaRaport();
}

int main() {
    demoEchipaAvansata();

    return 0;
}