def salario(horas, valor_hora=25):  
    if horas <= 40:
        return horas * valor_hora
    else:
        extra = horas - 40
        return (40*valor_hora) + (extra * valor_hora * 1.5)