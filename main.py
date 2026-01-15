from pyscript import document, display

def convert_temp(e):
    document.getElementById("output").innerHTML = ""
    fahrenheit = float(document.getElementById('temp').value)
    celsius = (fahrenheit - 32) * 5/9
    celsius = round(celsius, 2)
    display(f'Temperature in Celsius: {celsius}', target='output')
    if celsius >= 37.8:
        display(f'Fever', target='output')
    else:
        display(f'No fever', target='output')