@app.route('/form', methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        # Get form data
        name = request.form.get["name"]
        email = request.form.get["email"]
        gender = request.form.get["gender"]
        birth = request.form.get["birth"]
        population = request.form.get["population"]
        death = request.form.get["death"]

        # Append data to list
        data.append({
            "name": name,
            "email": email,
            "gender": gender,
            "birth": birth,
            "population": population,
            "death": death
        })
        data.append(new_entry)  # Store in list

    return render_template("form.html", data=data or [])
