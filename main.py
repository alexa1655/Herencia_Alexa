#referenciar las clases
from clases.alumnos import Alumno
from clases.profesores import Profesor
from clases.exalumnos import Exalumno

def main():
    #aplicacion de herencia
    #crear objeto de la clase
    #al= Alumno()
    #Llamadas a los metodos
    #al.leerDatosAlumno()
    #al.mostrarDatosPersona()
    #al.mostrarDatosAlumno()
    
    #prof = Profesor()
    #prof.leerDatosProfesor()
    #prof.mostrarDatosProfesor()
    
    #aplicacion de la herencia multiple
    #crear objeto de la clase exalumnos
    exa= Exalumno()
    exa.leerDatosPersona()
    exa.leerDatosAlumno()
    exa.leerDatosProfesor()
    exa.leerDatosExalumno()
    print("****************************")
    exa.mostrarDatosPersona()
    exa.mostrarDatosAlumno()
    exa.mostrarDatosProfesor()
    exa.mostrarDatosExalumno()
    
if __name__ == "__main__":
    main()
    