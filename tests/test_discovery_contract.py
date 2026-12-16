from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = (ROOT / "SKILL.md").read_text(encoding="utf-8")
STATE = (ROOT / "references/state-contract.md").read_text(encoding="utf-8")


class DiscoveryContractTests(unittest.TestCase):
    def test_every_user_request_is_traced_before_the_summary(self):
        gate = SKILL.split("## Fase 3", 1)[1].split("## Fase 4", 1)[0]
        self.assertIn("Contraste obligatorio", gate)
        self.assertIn("**todos** los mensajes del usuario", gate)
        self.assertIn("registrado | pendiente | descartado", gate)

    def test_a_draft_is_saved_after_each_round_and_read_on_resume(self):
        self.assertIn("discovery/borrador.md", SKILL)
        self.assertIn("Al retomar, leé el borrador primero", SKILL)

    def test_rounds_have_no_cap(self):
        self.assertIn("Sin tope de rondas", SKILL)

    def test_third_party_conditions_are_marked_without_stopping_the_rounds(self):
        self.assertIn("**verificada** (con la fuente) o **sin verificar**", SKILL)

    def test_state_belongs_to_active_orchestrator(self):
        for text in (SKILL, STATE):
            self.assertNotIn("jr-orchestrator", text)
        self.assertIn(".active-orchestrator-state.json", SKILL)
        self.assertIn(".active-orchestrator-state.json", STATE)


if __name__ == "__main__":
    unittest.main()
