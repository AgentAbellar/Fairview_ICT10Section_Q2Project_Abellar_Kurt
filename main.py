from pyscript import display, document

def add_brand(e):
    document.getElementById("output1").innerHTML = ""

    grade_seven = {'Victoria Fluro', 'Kaato Abura', 'Issac Banri', 'Jeremy Tomioka', 'Daewoo Paragas'}
    grade_eight = {'Ash Sachi', 'Iridescia Sachi', 'Mica Koizumi', 'Kaiya Sachisan'}
    grade_nine = {'Davu Mitchell', 'Pyo McMewson', 'Kura Mari'}
    grade_ten = {'Xiao Mao', 'Valerie Yeom', 'Erin Ramires'}

    members = grade_seven | grade_eight | grade_nine | grade_ten

    input_student1 = document.getElementById('input1').value
    input_student2 = document.getElementById('input2').value

    new_member = input_student1 + "" + input_student2

    members.add(new_member)

    total_members = len(members)
    
    member_list = "<br>".join(sorted(members))

    #display
    document.getElementById("output1").innerHTML = f'Members: <br> {new_member}'
    display(f'Members: {total_members}', target="output1")

def checkMem(e):
    list = ["Alexander Floro", "Prince Villianueva", "Mira Gille", "Gavin Taguiga", "Jose Marie Macaya"]
    First= ["Alexander", "Prince", "Mira", "Gavin", "Jose Marie"]
    Last= ["Floro", "Villianueva", "Gille", "Taguiga", "Macaya"]
    members= [
        ("Alexander", "Floro"),
        ("Prince", "Villianueva"),
        ("Mira", "Gille"),
        ("Gavin", "Taguiga"),
        ("Jose Marie", "Macaya"),
    ]
    num1= document.getElementById("num1").value.strip
    num2= document.getElementById("num2").value.strip

    name = "KurtPanda"
    
    if (num1, num2) in members:
        message = f"Yipee user, you're in the club!"
    else:
        message = f"Sorry user, you're not in the club."

        document.getElementById("output1").innerText = message