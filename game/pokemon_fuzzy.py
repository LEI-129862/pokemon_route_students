import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

'''
Cria um sistema Fuzzy que recebe como input a diferença dos niveis
e o efeito do ataque e devolve como input a probabilidade de ganhar
'''

def calculate_prob(level_input, effect_input):
    #Inputs
    levelDiff = ctrl.Antecedent(np.arange(-5,6,1),'levelDiff')
    effect = ctrl.Antecedent(np.arange(0,2.1,0.5 ),'effect')

    #Output
    winProb = ctrl.Consequent(np.arange(0,1.1,0.1),'winProb')

    #Funções de pertença da diferença de nível
    lowAdvantageFP = np.array([1,0.8,0.6,0.4,0.2,0,0,0,0,0,0])
    levelDiff['lowAdvantage'] = lowAdvantageFP

    equalFP = np.array([0,0.2,0.4,0.6,0.8,1,0.8,0.6,0.4,0.2,0])
    levelDiff['equal'] = equalFP

    highAdvantageFP = np.array([0,0,0,0,0.2,0.4,0.6,0.8,1,1])
    levelDiff['highAdvantage'] = highAdvantageFP

    #Funções de pertença do efeito
    weakFP = np.array([1, 0.5, 0, 0, 0])
    effect['weak'] = weakFP

    normalFP = np.array([0,0.5,1,0.5,0])
    effect['normal'] = normalFP

    strongFP= np.array([0,0,0,0.5,1])
    effect['strong'] = strongFP


    #Funções de pertença da probabilidade de ganhar
    lowFP = np.array([1,0.8,0.6,0.4,0.2,0,0,0,0,0,0])
    winProb['low'] = lowFP

    mediumFP = np.array([0,0.2,0.4,0.6,0.8,1,0.8,0.6,0.4,0.2,0])
    winProb['medium'] = mediumFP

    highFP = np.array([0,0,0,0,0.2,0.4,0.6,0.8,1,1])
    winProb['high'] = highFP

    # Regras fuzzy
    rule1 = ctrl.Rule(levelDiff['low_advantage'] & effect['weak'], winProb['low'])
    rule2 = ctrl.Rule(levelDiff['low_advantage'] & effect['normal'], winProb['low'])
    rule3 = ctrl.Rule(levelDiff['low_advantage'] & effect['strong'], winProb['medium'])
    rule4 = ctrl.Rule(levelDiff['equal'] & effect['weak'], winProb['low'])
    rule5 = ctrl.Rule(levelDiff['equal'] & effect['normal'], winProb['medium'])
    rule6 = ctrl.Rule(levelDiff['equal'] & effect['strong'], winProb['high'])
    rule7 = ctrl.Rule(levelDiff['high_advantage'] & effect['weak'], winProb['medium'])
    rule8 = ctrl.Rule(levelDiff['high_advantage'] & effect['normal'], winProb['high'])
    rule9 = ctrl.Rule(levelDiff['high_advantage'] & effect['strong'], winProb['high'])
    
    #Criação do sistema de de controlo usando as regras definidas anteriormente
    winProbCtrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6, rule7, rule8, rule9])
    #Criação do sistema de simulação para ser possível o cálculo da winProb
    winProbSim = ctrl.ControlSystemSimulation(winProbCtrl)
    
    #Introdução dos inputs
    winProbSim.input['levelDiff'] = level_input
    winProbSim.input['effect'] = effect_input

    #Cálculo de winProb
    winProbSim.compute()

    return winProbSim.output['winProb']
    


