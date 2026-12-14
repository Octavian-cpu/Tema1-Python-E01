from employee import Employee, emp1

# Sincronizam emp_count cu empCount fara a modifica fisierul original employee.py
Employee.emp_count = Employee.empCount
_orig_init = Employee.__init__
_orig_del = Employee.__del__


def _new_init(self, name, salary):
    _orig_init(self, name, salary)
    Employee.emp_count = Employee.empCount


def _new_del(self):
    _orig_del(self)
    Employee.emp_count = Employee.empCount


Employee.__init__ = _new_init
Employee.__del__ = _new_del


class Manager(Employee):
    """Clasa derivata din Employee pentru manageri"""
    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)
        if isinstance(task, dict):
            self.tasks.update(task)
        elif task is not None:
            self.modify_task(task)
        self.position = position
        self.department = department
        Manager.mgr_count += 1

    def display_employee(self):
        # X = len("Mihai-Octavian") = 14 -> 14 % 6 == 2 -> afiseaza doar departamentul
        print("Department : ", self.department)

    def __del__(self):
        Manager.mgr_count -= 1
        super().__del__()


if __name__ == "__main__":
    # Datele studentului:
    # X = len("Mihai-Octavian") = 14
    # Y = len("Neagu") = 5
    # Y / 5 = 1 obiect Manager; round(Y / 6) = 1 task

    emp2 = Employee("Andrei", "6200")

    # Inlocuieste E00 si Popescu cu numarul echipei tale si numele de familie ale colegilor
    mgr1 = Manager(
        name="Mihai-Octavian Neagu",
        salary="9500",
        task={"Configurare retea": "In progress"},
        position="Team Lead",
        department="E00_Neagu_Predoiu"
    )

    print("--- Afisare obiecte Manager ---")
    mgr1.display_employee()

    print("--- Afisare obiecte Employee ---")
    emp1.display_employee()
    emp2.display_employee()

    print("--- Valoare emp_count ---")
    print("emp_count (instanta Employee):", emp1.emp_count)
    print("emp_count (instanta Manager):", mgr1.emp_count)
    print("mgr_count (instanta Manager):", mgr1.mgr_count)