import re

class pilha:

   def __init__(self):
    self.dados = []

   def vazia(self):
    return len(self.dados) == 0

   def push(self,a):
    self.dados.append(a)

   def pop(self):
    if self.vazia():
      return None
    return self.dados.pop()
   
   def esvazia(self,a,b):
    suporte = []
    if self.vazia(): return None
    for i in range(a,b):
       self.pop()
       suporte.append(self.pop())
    return self.dados, suporte

def TraduzPosFixa (exp):
  def ordem(m):
    ordem = {'**': 3, '*': 2, '/': 2, '//': 2, '%': 2, '+': 1, '-': 1}
    return ordem.get(m,0)

  def opduplo(token):
     a= r[token]+r[token+1]
     if r[token]== r[token+1]:
        if operandos.vazia: operandos.push(a)
        elif ordem(a) <= ordem(r[token-1]):
               operandos.push(a)
               r.remove(r[token+1]) 
        else:
           operandos.pop()
           operandos.push(a)
           r.remove(r[token+1])
           operandos.push(r[token-1])
     return operandos

  def Parenteses_n(token, numeros):
     suporte1 = []
     suporte2 = []
     if numeros.vazia():
        d = token + 1 
        while d < len(r):
              if r[d] in [')','(']: break
              if r[d] not in ['+','-','*','**','/','//','%']:
                 numeros.push(r[d])
                 d += 1
              d += 1
        token = d
     u = False 
     for k in range(token,0,-1):
      if r[k] in [')']:
         u = True
         break
      if u == True:
         a = r.index(')')
         b = r.index('(')
         t = r[:b]
         c = r.index('(')
         for g in range(b,a,-1):
           numeros.pop()
           suporte1.append(numeros.pop())
         for h in range(a,c,-1):
            numeros.pop()
            suporte2.append(numeros.pop())
         for i in suporte1: numeros.push(suporte1[i])
         for j in suporte2: numeros.push(suporte2[j])
         for k in range(token,b,-1): numeros.push(r[k])
      elif u == False:
        d = token + 1 
        while d < len(r):
           if r[d] in [')','(']: break
           if r[d] not in ['+','-','*','**','/','//','%']:
              numeros.push(r[d])
              d += 1
           d += 1
        token = d
                   

  def Parenteses_o(token, operandos):
     suporte1 = []
     suporte2 = []
     if operandos.vazia():
        while d < len(r):
           if r[d] in [')','(']: break
           if r[d] in ['+','-','*','**','/','//','%']:
              operandos.push(r[d])
              d += 1
           d += 1
        token = d
     u = False 
     for k in range(0,token):
       if r[k] in ['(',')']:
          u = True
          break
     if u == True:
         a = r.index(')')
         b = r.index('(')
         for g in range(token,a,-1):
           operandos.pop()
           suporte1.append(operandos.pop())
         for h in range(a,b,-1):
            operandos.pop()
            suporte2.append(operandos.pop())
         for i in suporte1: operandos.push(suporte1[i])
         for j in suporte2: operandos.push(suporte2[j])
     else:
        d = token + 1 
        while d < len(r):
           if r[d] in [')','(']: break
           if r[d] in ['+','-','*','**','/','//','%']:
              operandos.push(r[d])
              d += 1
           d += 1
        token = d
      
        
  def Potencia(token,operandos):
    suporte = []
    if operandos.vazia() or operandos.pop() != '**':
        operandos.push(r[token])
    else:
       k = esvazia(operandos,0,len(r))
       operandos, suporte = k
       operandos.push(r[token])
       for l in suporte:
          operandos.push(suporte[l])
     
   
  numeros = pilha()
  operandos = pilha()
  r = re.findall(r"(\b\d*[\.]?\d+\b|[\(\)\+\*\-\/\%])", exp)
  for token in range(len(r)):
      if r[token] in ['+','-','*','**','/','//','%','(',')']:
         if r[token] == '(':
            continue
         elif r[token] == ')':
            Parenteses_o(token,operandos)
            Parenteses_n(token,operandos)
            continue
         elif r[token]== r[token-1]:
            opduplo(token)
            if r[token] == '**':
               Potencia(token, operandos)
               continue
            continue
         elif r[token] == r[token+1]: continue
         else:
            if operandos.vazia(): operandos.push(r[token])
            else:
               if ordem(r[token]) <= ordem(r[token-1]): operandos.push(r[token])
               else:
                  operandos.pop()
                  operandos.push(r[token])
                  operandos.push(r[token-1])
      else: numeros.push(r[token])
  if numeros.vazia() or operandos.vazia(): return None
  else: return numeros, operandos

def CalcPosFixa(numeros,operandos):
 resultado = pilha()
 while not operandos.vazia():
     token1 = float(numeros.pop())
     token2 = float(numeros.pop())
     operando = operandos.pop()
     print(f"token1: {token1}, token2: {token2}, operando: {operando}")
     if operando in ['+', '-', '*', '**', '/', '//', '%']:
        if operando == '+': resultado.push(token1 + token2) 
        elif operando == '-': resultado.push(token2 - token1) 
        elif operando == '*': resultado.push(token1 * token2) 
        elif operando == '/':
            if token2 == 0: return None
            resultado.push(token1/token2) 
        elif operando == '//':
            if token2 == 0: return None
            resultado.push(token1//token2) 
        elif operando == '%':
            if token2 == 0: return None
            resultado.push(token1%token2)     
        else: resultado.push(token2**token1)
     else:
         continue
 if resultado.vazia() :return None
 return resultado.pop()

while True:
  exp= input(">>>")
  if exp == "fim": break
  print("13")
  posfix = TraduzPosFixa(exp)
  print("12")
  if posfix is None:
      print ("Erro: expressão mal formada 1") 
      continue
  posfix_n, posfix_o = posfix
  resultado_final = CalcPosFixa(posfix_n,posfix_o)
  if  resultado_final is None: print ("Erro: expressão mal formada 2")
  else: print (resultado_final)
