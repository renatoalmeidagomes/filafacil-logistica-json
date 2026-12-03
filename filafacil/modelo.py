from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum

class Status(StrEnum):
   PENDENTE = "pendente"
   EM_ROTA = "em_rota"
   CONCLUIDA = "concluida"

class Prioridade(StrEnum):
   BAIXA = "baixa"
   MEDIA = "media"
   ALTA = "alta"

def _agora_utc() -> datetime:
   return datetime.now(timezone.utc)

@dataclass(frozen=True, slots=True)
class Coleta:
   """Uma solicitação de coleta. Imutável: mudanças geram uma nova Coleta."""

   id: int
   nome_cliente: str
   endereco: str
   quantidade_pacotes: int
   prioridade: Prioridade
   status: Status = Status.PENDENTE
   criado_em: datetime = field(default_factory=_agora_utc)

   def __post_init__(self) -> None:
      # Invariantes: valem para TODA Coleta, venha do menu ou do arquivo
      if self.id <= 0:
         raise ValueError(f"id deve ser positivo: {self.id}")
      if not self.nome_cliente.strip():
         raise ValueError("nome_cliente não pode ser vazio")
      if not self.endereco.strip():
         raise ValueError("endereco não pode ser vazio")
      if self.quantidade_pacotes <= 0:
         raise ValueError(f"quantidade_pacotes deve ser maior que zero: {self.quantidade_pacotes}")
      if self.criado_em.tzinfo is None:
         raise ValueError("criado_em precisa ter fuso horário")

def para_dict(coleta: Coleta) -> dict:
   """Coleta → dict pronto para JSON (só tipos que o JSON conhece)."""
   return {
      "id": coleta.id,
      "nome_cliente": coleta.nome_cliente,
      "endereco": coleta.endereco,
      "quantidade_pacotes": coleta.quantidade_pacotes,
      "prioridade": coleta.prioridade.value,
      "status": coleta.status.value,
      "criado_em": coleta.criado_em.isoformat(),
   }

def de_dict(dados: dict) -> Coleta:
   """dict vindo do JSON → Coleta (converte os tipos; as invariantes validam)."""
   return Coleta(
      id=int(dados["id"]),
      nome_cliente=str(dados["nome_cliente"]),
      endereco=str(dados["endereco"]),
      quantidade_pacotes=int(dados["quantidade_pacotes"]),
      prioridade=Prioridade(dados["prioridade"]),
      status=Status(dados["status"]),
      criado_em=datetime.fromisoformat(dados["criado_em"]),
   )