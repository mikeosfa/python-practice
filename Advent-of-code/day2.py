def calc_distance(directions):
    colours = 'roygbv'
    prev_letter = 'r'
    total_distance = 0

    ordered_directions = order_string(directions)
    for letter in ordered_directions:
        diff = colours.index(letter) - colours.index(prev_letter)
        total_distance += diff % 6 or 6
        prev_letter = letter

    return total_distance

def order_string(s):
    priority = 'rvbgyo' 
    return sorted(s,key=priority.index)

print (calc_distance('robvbvoovbrbrrgbovgbgorgobobgogobbbrrboovrrorrrrrbgrgorbrvororbroobbbooovogrbogbrbbgrborovvooooboorbbbrbbbrbvbvobbbbbbrroogrobvvrbbbrogrbvrborrvvrobbbgbgbororrrvorrvbbbobbrvvogboroobborroogrbbbogoborborbrvrbovboovbvoobobgvbvgrobbrrborrvooovgbrrvobbbooobrrovovvbrovovrrboooroobrrbboboogogvroorborvbrorovrboooroborvrvrobbboobvooovbborvrovbooobbvoobbrobrvvovrbgrobrbrobobrbvorvrogbgvovbbgvroogbogbvrobvooggbooooooororggrbrbbrovvobvogobgoororogbrobboobrgrgoobrrorrorogbrrrvrbrbrrrrrvrrbvorborgrrrrorbvbbrbogovboooooggbooorbogrorobrgvrroogororororgggrbovoggoogbbobbgvrbobgrbvorgbrvogggrorrogrrvogorvrovogoobvobvbvvbbvgbogoobbbobgbrrobrbvboboobbvvbrgrgboorggbroovvgbbbrobovbgboobgrbrbrovrbgoobrbbgooborgbobrrvbrgvboobrorgooroovrobbrbobbobbvoobobbobgbvoobobborogrbgoooobbbbbgobborggrvboorrvvvoobovgrobvbrbobvvgobbvobvrvbbrrgboogvboobbobvbogvrobobogrgborobbbbrobrbbboogrbrgobrorbgbvvgobrrorbobbgbvogoborbvgvvbbbvorgrrorborobboborbbboorvoovvbrbgbrobrrobrogvvoorroboobrrbrrgrgvvrrvbvroroobbrorboogrrgorvboobrvgbobbvbgvvbrvoooboovr'))

#print(order_string('vrvbvg'))