import sys

VERSAO_MINIMA = (3, 12)


def main() -> None:
   if sys.version_info < VERSAO_MINIMA:
      exigida = ".".join(map(str, VERSAO_MINIMA))
      atual = sys.version.split()[0]
      sys.exit(f"FilaFácil requer Python {exigida} ou superior (atual: {atual}).")

   print("FilaFácil Logística — ambiente pronto ✅")
   print(f"Python {sys.version.split()[0]}")
   print(f"Interpretador: {sys.executable}")


if __name__ == "__main__":
   main()