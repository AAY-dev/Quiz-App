from random import choice , shuffle

#quiz simple data base
quiz = {
"1.  What does CPU stand for?": [
"A. Central Process Unit",
"B. Central Processing Unit",
"C. Computer Personal Unit",
"D. Control Processing Utility"
],

"2.  Which language is mainly used for web page structure?": [
"A. CSS",
"B. Python",
"C. HTML",
"D. SQL"
],

"3.  Which language is commonly used for styling web pages?": [
"A. Java",
"B. CSS",
"C. PHP",
"D. SQL"
],

"4.  Which language is mainly used for server-side web development?": [
"A. PHP",
"B. HTML",
"C. CSS",
"D. JSON"
],

"5.  Which symbol is used to start a variable in PHP?": [
"A. #",
"B. %",
"C. &",
"D. $"
],

"6.  Which SQL command is used to create a table?": [
"A. BUILD",
"B. CREATE",
"C. NEW",
"D. MAKE"
],

"7.  Which JavaScript method writes to the browser console?": [
"A. console.log()",
"B. print()",
"C. echo()",
"D. log.console()"
],

"8.  Which HTML tag creates a heading?": [
"A. <head>",
"B. <h1>",
"C. <title>",
"D. <heading>"
],

"9.  Which Python keyword creates a loop?": [
"A. repeat",
"B. for",
"C. loop",
"D. iterate"
],

"10. Which CSS property changes font size?": [
"A. font-style",
"B. text-size",
"C. font-size",
"D. size-font"
],

"11. What symbol ends a statement in many languages like JavaScript?": [
"A. :",
"B. ;",
"C. .",
"D. !"
],

"12. Which database is commonly used with PHP?": [
"A. MySQL",
"B. Excel",
"C. MongoText",
"D. HTMLDB"
],

"13. Which Python structure stores multiple values in order?": [
"A. Dictionary",
"B. Set",
"C. List",
"D. Boolean"
],

"14. Which HTML tag is used for user input?": [
"A. <input>",
"B. <text>",
"C. <enter>",
"D. <forminput>"
],

"15. Which SQL command removes a table completely?": [
"A. DELETE",
"B. REMOVE",
"C. DROP",
"D. CLEAR"
],

"16. Which JavaScript keyword defines a constant variable?": [
"A. let",
"B. const",
"C. var",
"D. static"
],

"17. Which CSS property centers text?": [
"A. align-text",
"B. center",
"C. text-align",
"D. font-align"
],

"18. Which Python function gets user input?": [
"A. scan()",
"B. input()",
"C. read()",
"D. get()"
],

"19. Which HTML tag creates an ordered list?": [
"A. <ul>",
"B. <list>",
"C. <ol>",
"D. <li>"
],

"20. Which SQL command sorts results?": [
"A. SORT BY",
"B. ORDER BY",
"C. ARRANGE",
"D. GROUP"
]
}

# stock the quiz that already shower up before make it empty every time we start the game
oldQuiz = {}

answers = [
"B", "C", "B", "A", "D",
"B", "A", "B", "B", "C",
"B", "A", "C", "A", "C",
"B", "C", "B", "C", "B"
]



#main functionality 
def askForLevel():
    global n
    
    print("-------------------- Pick the Level ------------------------------")
    level = input(" Pick the Level : \n 1- easy \n 2- medium \n 3- hard \n choice : ")
    while ( level.lower() not in ["easy" , "medium" , "hard" , "1" , "2" , "3"] ):
        level = input(" Pick the Level : \n 1- easy \n 2- medium \n 3- hard \n choice : ")
    print("------------------------------------------------------------------")
    
    
    if level == "easy":
        n = 5
    elif level == "medium":
        n = 10
    else:
        n = 20
    print()
    
def game():
    score = 0
    for i in range(n):
        print("-------------------- Start the Quiz ------------------------------")
        randomQuiz = choice(list(quiz.keys()))
        while ( randomQuiz in list(oldQuiz.keys()) ):
            randomQuiz = choice(list(quiz.keys()))
            
        oldQuiz[randomQuiz] = quiz[randomQuiz]
        print( "- " + randomQuiz[ randomQuiz.find(".")+2 : ] )
        print()
        for option in quiz[randomQuiz]:
            print( option )
        
        index = int(randomQuiz[0:randomQuiz.find(".")]) - 1
        
        answer = input("Answer : ")
        while ( answer.upper() not in ["A","B","C","D"] ):
            answer = input("Answer : ")
        
        if ( answer.upper() == answers[index] ):
            score += 1
            print("True")
        else:
            print("False")

        print("------------------------------------------------------------------")
        print()

    if ( score >= n//2 and score < n  ):
        print("Not Bad :/")
    elif ( score == n ):
        print("OMG :o")
    else:
        print("Educate your self bro :(")  


askForLevel()
game()