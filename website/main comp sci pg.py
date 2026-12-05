from flask import Flask, render_template, request, redirect, url_for
import pandas as pd
import plotly.express as px

# Flask app 
app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/index2')
def index2():
    population_df = pd.read_csv("population.csv")
    # create a line chart
    fig = px.line(population_df, x="Quarter", y="VALUE", title="Population Growth Over Time")
    # width and height of the graph
    fig.update_layout(width=800, height=600)
    # convert plotly figure to HTML for embedding
    graph = fig.to_html(full_html=False)
    return render_template("index2.html", bar_html=graph)

@app.route('/births')
def births():
    births_df = pd.read_csv("births registered.csv")
    # create a line chart
    fig = px.line(births_df, x="Quarter", y="VALUE", title="Births Registered Over Time")
    # width and height of the graph
    fig.update_layout(width=800, height=600)
    # convert plotly figure to HTML for embedding
    graph = fig.to_html(full_html=False)
    return render_template("births.html", graph=graph)

@app.route('/deaths')
def deaths():
    deaths_df = pd.read_csv("deaths registered.csv")
    # create a line chart
    fig = px.line(deaths_df, x="Quarter", y="VALUE", title="Deaths Registered Over Time")
    # width and height of the graph
    fig.update_layout(width=800, height=600)
    # convert plotly figure to HTML for embedding
    graph = fig.to_html(full_html=False)
    return render_template("deaths.html", graph=graph)

@app.route('/pop_charts')
def pop_charts():
    population_df = pd.read_csv("population.csv")
    # create bar chart
    fig = px.bar(population_df, x='Quarter', y='VALUE', title="Population Growth Over Time")
    # width and height of the chart
    fig.update_layout(width=800, height=600)
    # convert figure to HTML for embedding
    chart = fig.to_html(full_html=False)
    return render_template("pop_charts.html", chart=chart)

@app.route('/births_charts')
def births_charts():
    births_df = pd.read_csv("births registered.csv")
    # create bar chart
    fig = px.bar(births_df, x='Quarter', y='VALUE', title="Births Registered Over Time")
    # width and height of the chart
    fig.update_layout(width=800, height=600)
    # convert figure to HTML for embedding
    chart = fig.to_html(full_html=False)
    return render_template("births_charts.html", chart=chart)

@app.route('/deaths_charts')
def deaths_charts():
    deaths_df = pd.read_csv("deaths registered.csv")
    # create bar chart
    fig = px.bar(deaths_df, x='Quarter', y='VALUE', title="Deaths Registered Over Time")
    # width and height of the chart
    fig.update_layout(width=800, height=600)
    # convert figure to HTML for embedding
    chart = fig.to_html(full_html=False)
    return render_template("deaths_charts.html", chart=chart)

@app.route('/brief')
def brief():
    return render_template("brief.html")

@app.route('/form1')
def form1():
    return render_template("form1.html")







app.run(host='0.0.0.0', port=6001, debug=False)

