def main():

    print("Hello from sbc-g06-p2!")
    from pathlib import Path
    fichero = Path("/home/aula1008/Descargas/base_laboral.txt")
    texto = fichero.read_text()
    
    class Regla:
        def __int__(self,cons,resto):
            self.cons = cons 
            self.resto = resto
    
    for line in texto.split("\n"):
    	if line.startswith('#') or not line:
    		continue
    	cons, resto = line.split(":-")
    	cons = cons.strip()
    	antecedentes = rest.split(",")
    	print(line)


if __name__ == "__main__":
    main()
    

