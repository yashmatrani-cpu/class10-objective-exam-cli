from pymongo import MongoClient
import json
from difflib import SequenceMatcher

def get_similarity(user_ans, computer_ans):
      user_ans = user_ans.strip().lower()
      computer_ans = computer_ans.strip().lower()
      matcher = SequenceMatcher(None, user_ans, computer_ans)# returns value b/w 0-1 float

      if matcher.ratio() >= 0.75:
            return True
      else:
           return False



#2. conduct a intiall test from user to see if he/she if strong medium or weak.


# 2--I Testing and getting score out of 15.
def getting_score():
      score = 0
# print(strength[1]) -->medium

      with open('question.json','r') as src:
         data = json.load(src);

      while (data[0]['dup_test_q']):
        print(f"Questions left: {len(data[0]['dup_test_q'])}") #showing user how much questions
        print(data[0]['dup_test_q'][0]["question"])
        

        user_ans = input('Enter your answer: ')
        computer_ans = data[0]['dup_test_q'][0]["answer"]
        data[0]["dup_test_q"].pop(0)

        sim = get_similarity(user_ans, computer_ans)
           

        if sim == True:
              print('Correct answer!')
              score+=1
        else:
              print('wrong answer')
              score+=0
      return score

# 2--II on the bases of score getting strength
def get_strength():
        score = getting_score();
        strength = ['weak', 'medium', 'strong']
        
        if score == 15:
                    print(f'your strength is {strength[2]}')    
                    return [strength[2],score]
        elif score < 15 and score >= 10:
                      print(f'your strength is {strength[1]}')    
                      return [strength[1],score]
                      
        else:
                      print(f'your strength is {strength[0]}')    
                      return [strength[0],score]
                    

def initiall_test(name, get_strength):
          res_arr = get_strength()

          score = res_arr[1]
          strength = res_arr[0]

          with open('db.txt','a') as src:
                user_score_strength = {
                      'name':name,
                      'score':score,
                      'strength':strength,
                      "test_taken":True
                }
                src.write(str(user_score_strength))

                result = collection.insert_one(user_score_strength)


def easy_set_q():
      with open('question.json','r') as src:
             data = json.load(src)

             total_q = []

             for item in data:#items refers to dict in list data
                    for i in range(1,8):#8 is exclusive.
                           if f"arr{i}" in item:
                                  total_q.extend(item[f"arr{i}"])

             question_left = len(total_q)
             e_score = 0
      

             #displaying question one by one.
             q = 0
             while q<len(total_q):
                     print(total_q[q]['question'])
                     user_ans = str(input('Enter your answer (exit for exit): '))
                     if user_ans == 'exit':
                                   print(f"Your score is {e_score} and you attempt {q} questions.") 
                                   break
                     comp_ans =  total_q[q]['answer']
                     sim = get_similarity(user_ans, comp_ans)
                     if sim==False:
                            question_left-=1
                            print(f'Wrong better luck next time, {question_left} questions left.')
                            q+=1
                            continue
                     elif sim==True:
                            question_left-=1
                            print(f'Correct answer, {question_left} questions left.')
                            e_score+=1 
                            q+=1     
                            continue
             return e_score         


def med_set_q():
      with open('question.json','r') as src:
             data = json.load(src)

             total_q = []

             for item in data:#items refers to dict in list data
                    for i in range(8,15):#13 is exclusive.
                           if f"arr{i}" in item:
                                  total_q.extend(item[f"arr{i}"])

             question_left = len(total_q)
             m_score = 0
      

             #displaying question one by one.
             q = 0
             while q<len(total_q):
                     print(total_q[q]['question'])
                     user_ans = str(input('Enter your answer (exit for exit): '))
                     if user_ans == 'exit':
                            m_sim = get_similarity('exit',user_ans)
                            if m_sim == True:
                                   print(f"Your score is {m_score} and you attempt {q} questions.")
                                   break
                            
                     comp_ans =  total_q[q]['answer']
                     sim = get_similarity(user_ans, comp_ans)
                     if sim==False:
                            question_left-=1
                            print(f'Wrong better luck next time, {question_left} questions left.')
                            q+=1
                            continue
                     elif sim==True:
                            question_left-=1
                            print(f'Correct answer, {question_left} questions left.')
                            m_score+=1 
                            q+=1     
                            continue
             return m_score          

def hard_set_q():
      with open('question.json','r') as src:
             data = json.load(src)

             total_q = []

             for item in data:#items refers to dict in list data
                    for i in range(15,21):#13 is exclusive.
                           if f"arr{i}" in item:
                                  total_q.extend(item[f"arr{i}"])

             question_left = len(total_q)
             h_score = 0
      

             #displaying question one by one.
             q = 0
             while q<len(total_q):
                     print(total_q[q]['question'])
                     user_ans = str(input('Enter your answer (exit for exit): '))
                     if user_ans == 'exit':
                            h_sim = get_similarity('exit',user_ans)
                            if h_sim == True:
                                   print(f"Your score is {h_score} and you attempt {q} questions.")
                                   break
                            
                     comp_ans =  total_q[q]['answer']
                     sim = get_similarity(user_ans, comp_ans)
                     if sim==False:
                            question_left-=1
                            print(f'Wrong better luck next time, {question_left} questions left.')
                            q+=1
                            continue
                     elif sim==True:
                            question_left-=1
                            print(f'Correct answer, {question_left} questions left.')
                            h_score+=1 
                            q+=1     
                            continue
             return h_score          
# connecting to DB
uri = "mongodb://localhost:27017/"
client = MongoClient(uri)

db = client["my_database"]
collection = db["my_collection"]

## menu
while True:
      print("\n---- Developed By < YashDevelopers/> ----\nThis is ultimate exam pack, for SST, MATH's and SCIENCE of class 10h\nIf you can finish this whole programm in 4 hours you're done\nDon't leave in between this programme doesn't have memory\n")
      name = str(input('Enter your name:'))
      name = name.strip().lower()
      if name == '':
           print('Error: Name not found exiting programm')
           exit()  
      user = collection.find_one({'name':name})

      ## for new user
      if user == None:
             initiall_test(name, get_strength)     
             user = collection.find_one({'name':name})

      match user['test_taken']:
             case False:
                    initiall_test(name, get_strength)
                    user = collection.find_one({'name': name})
             case True:
                     score = user['score']
                     strength = user["strength"]
                     strength = strength.strip().lower()

                     match strength:
                            case 'strong':
                                   print("You've score very good marks in initiall test, so without wasting time let's move towards hard set of quetions, no easy and medium set of questions for you.")

                                   hard_score_c = hard_set_q()
                                   hard_percentage_c = (hard_score_c/60)*100

                                   collection.update_one({"name":name},{
                                          "$push":{'hard_score':hard_score_c,"hard_percentage":hard_percentage_c}
                                   })

                                   if hard_percentage_c < 33:
                                          print("Python know's that you've potential don't give up!")

                                          hard_score_c2 = hard_set_q()
                                          hard_percentage_c2 = (hard_score_c2/60)*100
                                          collection.update_one({"name":name},{
                                                                                    "$push":{'hard_score':hard_score_c2,"hard_percentage":hard_percentage_c2}
                                                                             })
                                          

                                          if hard_percentage_c2 < 33:
                                                 print("You're again failed the test, go do some rest and then comeback again solving this whole programme.")
                                                 break
                                   else:
                                          print(f"Nice you scored {hard_score_c} marsk and {hard_percentage_c}% if your marks is low atleast you passed the test. Now this programme is over for you, best of luck.")         
                                          break     

                            case "medium":
                                   print(f"You've scored {score} marks in first test, which is average so you get {strength} strength tag.")

                                   ch2 = str(input(f"As you lie between strong and weak players you've a choice to skip ANY ONE SET OF QUESTIONS, easy OR medium\nType 1 to skip easy level\nType 2 to skip medium level :   "))
                                   ch2 = ch2.strip().lower()
                                   match ch2:
                                          case '1':
                                                 print("Next level choice, directly mocing to medium and hard questions, let's begin.")

                                                 print("----Medium Level Questions----")
                                                 med_score_b = med_set_q()
                                                 med_percentage_b = (med_score_b/70)*100

                                                 collection.update_one({"name":name},
                                                                       {"$push":{
                                                                              "med_score":med_score_b,
                                                                              "med_percentage":med_percentage_b
                                                                       }})

                                                 if med_percentage_b < 33:
                                                      a = str(input((f"You've failed the medium level test, with score {med_score_b} and percentage {med_percentage_b}. Now it's your do you want to attempt the test again?(yes OR no):  ")))
                                                      a = a.strip().lower()
                 
                                                      match a:
                                                             case 'yes':
                                                                    med_score_b2 = med_set_q()
                                                                    med_percentage_b2 = (med_score_b2/70)*100

                                                                    collection.update_one({"name":name},
                                                                           {"$push":{
                                                                                  "med_score2":med_score_b2,
                                                                                  "med_percentage2":med_percentage_b2
                                                                           }}
                                                                    )

                                                                    print(f"yeah don't thik about score that's {med_score_b2} now, if your percentage that's {med_percentage_b2} is low again let's recover in hard level questions. Let's move ahead. ")
                                                             case "no":
                                                                    print("Sure no problem let's moce to last set, hardest set.")
                                                             case _:
                                                                    print("Invalid output")
                                                                    continue 
                                                                   
                                                 print("Let's explore different level's difficulty")
                                                 print("\n----Hard Level Questions\n----")

                                                 hard_score_b = hard_set_q()
                                                 hard_percentage_b = (hard_score_b/60)*100

                                                 collection.update_one({"name":name},{
                                                        "$push":{
                                                               "hard_score":hard_score_b,
                                                               "hard_percentage":hard_percentage_b
                                                        }
                                                 })

                                                 print(f"you've scored {hard_score_b} and percentage {hard_percentage_b}, if you failed this test no problem, as you're already of med. level, you'ce successfully completed this programme, best of luck for your exams!")

                                                 break

                                          case '2':
                                                 print("Yeah, wise move why don't you skip hard questions, respect--, by the way let's begin with easy set of questions")

                                                 print("\n----Easy Level Questions----\n")

                                                 easy_score_b = easy_set_q()
                                                 easy_percentage_b = (easy_score_b/70)*100

                                                 collection.update_one({
                                                        "name":name
                                                 },{
                                                        "$push":{
                                                               'easy_score':easy_score_b,
                                                               "easy_percentage":easy_percentage_b
                                                        }
                                                 })

                                                 if easy_percentage_b<33:
                                                        print(f"man...you can't even deal with basics?, and skipped medium questions, thinking that you're a master, retry easy questions")

                                                        print("\n----Easy Levels Questions----\n")

                                                        easy_score_b2 = easy_set_q()
                                                        easy_percentage_b2 = (easy_score_b2/70)*100

                                                        collection.update_one({"name":name},{
                                                               "$push":{
                                                                      "easy_score":easy_score_b2,
                                                                      "easy_percentage":easy_percentage_b2
                                                               }
                                                        })


                                                        print(f"You've scored {easy_score_b2} marks and {easy_percentage_b2}%, if you're fail no-one can help except you.Play this programme again if yopu're fail. By the you successfully ended the programme, bye, good luck for your exams.")
                                                        break

                            case 'weak':
                                   print(f"You've scored {score} score in initiall_test which is quite low. Let's start with easy level questions, containing 6 questions, each value 1 score.")

                                   print('----Easy Level Questions----')
                                   easy_score = easy_set_q()
                                   easy_percentage = (easy_score/70)*100

                                   collection.update_one({
                                          'name':name},
                                          {'$push':{'easy_score':easy_score, "easy_percentage":easy_percentage}}
                                   )

                                   if easy_percentage < 33:
                                          print(f"You've failed the test with {easy_percentage}% ans {score} score.Try again")

                                          easy_score2 = easy_set_q()
                                          easy_percentage2 = (easy_score2/70)*100

                                          if easy_percentage2 < 33:
                                                 print("Even the basics are asking for a rematch—take a breather, review the fundamentals, and come back sharper. Let's forget this one and move to medium leveel questions.")

                                                 collection.update_one({'name':name},{
                                                        "$push":{"easy_score2":easy_score2,"easy_percentage2":easy_percentage2}
                                                 })
                                          else:
                                                 print(f"Solid percentage {easy_percentage2}%. Let move further towards medium level questions.")  
                                                 collection.update_one({'name':name},{
                                                                                                         "$push":{"easy_score2":easy_score2, "easy_percentage2":easy_percentage2}
                                                                                                  })
                                   else:
                                          print("Warm-up's over. You've earned the next level—let's see how you handle Medium.")    
                                          


                                   print('----Medium Level Questions----')

                                   med_score = med_set_q()
                                   med_percentage = (med_score/70)*100

                                   collection.update_one({"name":name},{
                                          "$push":{
                                                 "med_score":med_score,
                                                 "med_percentage":med_percentage
                                          }
                                   })

                                   if med_percentage < 33:
                                          print(f"You've scored {med_score} in medium difficulty test with percentage {med_percentage}. You're failed at it try again.")

                                          collection.update_one({"name":name},{'$push':{"med_percentage":med_percentage, "med_score":med_score}})

                                          med_score2 = med_set_q()
                                          med_percentage2 = (med_score2/70)*100

                                          collection.update_one({
                                                 "name":name
                                          },{
                                                 "$push":{
                                                        "med_score2":med_score2,
                                                        "med_percentage2":med_percentage2
                                                 }
                                          })

                                          if med_percentage2 < 33:
                                                 print("Two strikes on Medium—looks like Easy mode is still your ceiling, not this tier. By the way let's move to next level best of luck")

                                                 collection.update_one({
                                                        "name":name
                                                 },
                                                 {"$push":{
                                                        "med_score2":med_score2,
                                                        "med_percentage":med_percentage2
                                                 }})              
                                          
                                   print("If you sore good scroe you've clearity of concepts, let's move towards hard question. ")

                                   print("----Hard level questions----")

                                   hard_score = hard_set_q()
                                   hard_percentage = (hard_score/60)*100

                                   collection.update_one({
                                          'name':name
                                   },{
                                          "$push":{
                                                 "hard_score":hard_score,
                                                 "hard_percentage":hard_percentage
                                          }
                                   })

                                   if hard_percentage < 33:

                                         while True:
                                          ch = input(str(f"You'ce scored {hard_score} in hard levele test with percentage {hard_percentage} but no problem these questions are really hard\nYour call:\nDo you want to give the test again(yes or no)? :  "))
                                          ch = ch.strip().lower()

                                          match ch:
                                                case 'yes':
                                                       hard_score2 = hard_set_q()
                                                       hard_percentage2 = (hard_score2/60)*100

                                                       if hard_percentage2 < 33:
                                                              print(f"No problem atleast you've tried you've successfully completed this programme, good luck for your exams!. \nscore:{hard_score2}\npercentage:{hard_percentage2}")

                                                              collection.update_one(
                                                                     {"name":name},{
                                                                            "$push":{
                                                                                   "hard_score2":hard_score2,
                                                                                   "hard_percentage2":hard_percentage2
                                                                            }
                                                                     }
                                                              )
                                                              break
                                                       else:
                                                              print(f"Just fire❤️‍🔥, you've scored above 33% in hard leel test in attempt 2. This programme is over and you've killed it good luck for your exams. score:{hard_score2}\npercentage:{hard_percentage2}")  

                                                              collection.update_one(
                                                                                                                                   {"name":name},{
                                                                                                                                          "$push":{
                                                                                                                                                 "hard_score2":hard_score2,
                                                                                                                                                 "hard_percentage2":hard_percentage2
                                                                                                                                          }
                                                                                                                                   }
                                                              
                                                                                                                     )   
                                                              break 
                                                case 'no':
                                                       print("No problem you've completed this programme respect++. Best of luck for your exams.")
                                                       break
 
                                                case _:
                                                       print('Invalid input')
                                                       continue   


                                   

                  
      





                         
