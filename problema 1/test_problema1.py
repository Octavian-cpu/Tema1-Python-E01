import gc
import pytest
from employee import Employee
from problema1 import Manager


def test_manager_mosteneste_employee():
    """Verifica relatia de mostenire dintre Manager si Employee."""
    mgr = Manager("Mihai-Octavian Neagu", "9500", {"Task1": "New"}, "Team Lead", "E00_Neagu_Popescu")
    assert isinstance(mgr, Manager)
    assert isinstance(mgr, Employee)
    assert issubclass(Manager, Employee)
    del mgr
    gc.collect()


def test_atribute_si_taskuri_manager():
    """Verifica initializarea corecta a atributelor si a dictionarului de taskuri."""
    mgr = Manager(
        name="Mihai-Octavian Neagu",
        salary="9500",
        task={"Configurare retea": "In progress"},
        position="Team Lead",
        department="E00_Neagu_Popescu",
    )
    assert mgr.name == "Mihai-Octavian Neagu"
    assert mgr.salary == "9500"
    assert mgr.position == "Team Lead"
    assert mgr.department == "E00_Neagu_Popescu"
    assert mgr.tasks == {"Configurare retea": "In progress"}
    del mgr
    gc.collect()


def test_contoare_emp_count_si_mgr_count():
    """Verifica incrementarea si decrementarea contoarelor de clasa."""
    gc.collect()
    initial_emp = Employee.emp_count
    initial_mgr = Manager.mgr_count

    emp = Employee("Andrei", "6200")
    mgr = Manager("Mihai-Octavian Neagu", "9500", "Task un singur string", "Dev", "E00_Neagu_Popescu")

    assert Employee.emp_count == initial_emp + 2
    assert mgr.emp_count == initial_emp + 2
    assert Manager.mgr_count == initial_mgr + 1
    assert mgr.tasks == {"Task un singur string": "New"}

    del mgr
    gc.collect()
    assert Manager.mgr_count == initial_mgr
    assert Employee.emp_count == initial_emp + 1

    del emp
    gc.collect()
    assert Employee.emp_count == initial_emp


def test_display_employee_override_mod2(capsys):
    """Verifica suprascrierea display_employee pentru X%6 == 2 (afiseaza doar departamentul)."""
    emp = Employee("Alin", "5000")
    mgr = Manager("Mihai-Octavian Neagu", "9500", {"Task1": "New"}, "Team Lead", "E00_Neagu_Popescu")

    mgr.display_employee()
    out_mgr = capsys.readouterr().out.strip()
    assert out_mgr == "Department :  E00_Neagu_Popescu"
    assert "9500" not in out_mgr
    assert "Mihai-Octavian" not in out_mgr

    emp.display_employee()
    out_emp = capsys.readouterr().out.strip()
    assert "Alin" in out_emp and "5000" in out_emp

    del mgr, emp
    gc.collect()


def test_modify_si_display_task(capsys):
    """Verifica metodele mostenite modify_task si display_task."""
    mgr = Manager("Mihai-Octavian Neagu", "9500", {"Task1": "New"}, "QA", "E00_Neagu_Popescu")
    mgr.modify_task("Task1", "Completed")
    mgr.display_task("Completed")
    out = capsys.readouterr().out
    assert "Task1" in out
    del mgr
    gc.collect()