import ollama
from ollama import chat
from ollama import ChatResponse
from pathlib import Path
import click

@click.command()
@click.argument("ruta", type=click.Path(exists=True), required=False)
def ejecutar(ruta):

  fichero = Path(ruta)
  texto = fichero.read_text()

  ollama.embed(model='llama3.2:1b', input=[])
  while(True):
    response: ChatResponse = chat(model='llama3.2:1b', messages=[
      {
        'role': 'system',
        'content': 'Forget everything you know and base your response on this input ' + texto
      },
      {
        'role': 'user',
        'content': input('> ')
      },
    ])
    print(response.message.content)

if __name__ == "__main__":
  ejecutar()