#  MATH6 (ADSTAT)

#  PARTIAL AND MULTIPLE CORRELATION

#  MEMBERS:
#  SALAPONG, DONN RONNIEL G.
#  BRIONES,  MIKKO ERRON C.

from flask import Flask, request, render_template_string
import math

app = Flask(__name__)

def sum_values(values):
    total = 0
    for v in values:
        total += v
    return total

def power(x, y):
    result = 1
    for _ in range(y):
        result *= x
    return result

def rank_avg(value, column, ascending=True):
    sorted_vals = sorted(column) if ascending else sorted(column, reverse=True)
    indices = []
    for i in range(len(sorted_vals)):
        if sorted_vals[i] == value:
            indices.append(i + 1)
    if len(indices) == 0:
        return 0
    avg_rank = sum_values(indices) / len(indices)
    return avg_rank

def get_interpretation(correlation_value, multiple=False):
    abs_val = round(abs(correlation_value), 2)  # match the 2 decimals shown
    
    if multiple:
        if abs_val == 1.00:
            return "Perfect Correlation"
        elif 0.50 <= abs_val < 1.00: #near papunta sa 1 kaya above or equal to 0.5
            return "Better Linear Relationship"
        elif 0 < abs_val < 0.50: #near papunta sa 0 kaya less than 0.5
            return "Worse Linear Relationship"
        else:
            return "No Relationship"

    if abs_val == 1.00:
        interpretation = "Perfect"
    elif 0.91 <= abs_val <= 0.99:
        interpretation = "Very high"
    elif 0.71 <= abs_val <= 0.90:
        interpretation = "High"
    elif 0.51 <= abs_val <= 0.70:
        interpretation = "Moderate"
    elif 0.31 <= abs_val <= 0.50:
        interpretation = "Low"
    elif 0.01 <= abs_val <= 0.30:
        interpretation = "Negligible"
    else:
        interpretation = "No correlation"
    
    if abs_val == 0:
        sign = ""
    elif correlation_value > 0:
        sign = "Positive"
    elif correlation_value < 0:
        sign = "Negative"
    else:
        sign = ""
    
    if sign:
        return f"{interpretation} {sign}"
    else:
        return interpretation

html_template = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta charset="utf-8" />
<style>
@import url("https://fonts.googleapis.com/css?family=Montserrat:700,400");

* {
  -webkit-font-smoothing: antialiased;
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

body {
  font-family: "Montserrat", Helvetica, Arial, sans-serif;
  background-color: #ffffff;
}

.adstat {
  background-color: #ffffff;
  width: 100%;
  min-width: 1920px;
  min-height: 1961px;
  display: flex;
  flex-direction: column;
}

.text-wrapper {
  width: 1920px;
  height: 58px;
  margin-top: 42px;
  font-weight: 700;
  color: #000000;
  font-size: 40px;
  text-align: center;
  letter-spacing: 0;
  line-height: normal;
}

.input-fields {
  margin-left: 126px;
  width: 1667px;
  height: 869px;
  position: relative;
  margin-top: 35px;
  background-color: #d9d9d9;
  border: 1px solid #2a2a2a;
}

.partial-or-multiple {
  position: absolute;
  top: 649px;
  left: 872px;
  width: 756px;
  height: 85px;
}

.correlrel-label {
  position: absolute;
  top: 0;
  left: 0;
  width: 752px;
  font-weight: 400;
  color: #000000;
  font-size: 24px;
  letter-spacing: 0;
  line-height: normal;
  white-space: nowrap;
}

.dropdown {
  position: absolute;
  top: 41px;
  left: 0;
  width: 752px;
  height: 44px;
  background-color: #ffffff;
  border: 1px solid #2a2a2a;
  font-family: "Montserrat", Helvetica;
  font-weight: 400;
  color: #000000;
  font-size: 20px;
  padding: 0 19px;
  cursor: pointer;
}

.dropdown option:first-child {
  color: #818181;
}

.xcol {
  position: absolute;
  top: 39px;
  left: 44px;
  width: 1584px;
  height: 85px;
}

.p {
  position: absolute;
  top: 0;
  left: 0;
  width: 1580px;
  font-weight: 400;
  color: #000000;
  font-size: 24px;
  letter-spacing: 0;
  line-height: normal;
  white-space: nowrap;
}

.input-field {
  position: absolute;
  top: 41px;
  left: 0;
  width: 1580px;
  height: 44px;
  background-color: #ffffff;
  border: 1px solid #2a2a2a;
  font-family: "Montserrat", Helvetica;
  font-weight: 400;
  color: #000000;
  font-size: 20px;
  padding: 0 19px;
}

.input-field::placeholder {
  color: #818181;
}

.ycolval {
  position: absolute;
  top: 283px;
  left: 44px;
  width: 1584px;
  height: 85px;
}

.compute {
  position: absolute;
  top: 771px;
  left: 44px;
  width: 1582px;
  height: 59px;
}

.compute-button {
  position: absolute;
  top: 0;
  left: 0;
  width: 1580px;
  height: 59px;
  background-color: #257c3c;
  border: 1px solid #2a2a2a;
  cursor: pointer;
  transition: background-color 0.2s;
}

.compute-button:hover {
  background-color: #1e6330;
}

.compute-button-label {
  position: absolute;
  top: 16px;
  left: 0;
  width: 1580px;
  font-weight: 700;
  color: #ffffff;
  font-size: 24px;
  text-align: center;
  letter-spacing: 0;
  line-height: normal;
  white-space: nowrap;
  pointer-events: none;
}

.xcol-val {
  position: absolute;
  top: 527px;
  left: 44px;
  width: 1584px;
  height: 85px;
}

.pearson-or-rank {
  position: absolute;
  top: 649px;
  left: 44px;
  width: 756px;
  height: 85px;
}

.correltype-label {
  position: absolute;
  top: 0;
  left: 0;
  width: 720px;
  font-weight: 400;
  color: #000000;
  font-size: 24px;
  letter-spacing: 0;
  line-height: normal;
  white-space: nowrap;
}

.xcol-2 {
  position: absolute;
  top: 405px;
  left: 44px;
  width: 1584px;
  height: 85px;
}

.xcol-3 {
  position: absolute;
  top: 161px;
  left: 44px;
  width: 1584px;
  height: 85px;
}

.all-of-these-show-up {
  margin-left: 125px;
  width: 1666.22px;
  margin-top: 57px;
  display: flex;
  flex-direction: column;
  gap: 0px;
  margin-bottom: 50px;
}

.showtable-frominput {
  margin-left: 475px;
  width: 726px;
  height: 51px;
  position: relative;
}

.ycol-tableheader {
  position: absolute;
  top: 0;
  left: 0;
  width: 240px;
  height: 51px;
  background-color: #d9d9d9;
  border: 1px solid #2a2a2a;
}

.tableheader {
  position: absolute;
  top: 0;
  left: 480px;
  width: 240px;
  height: 51px;
  background-color: #d9d9d9;
  border: 1px solid #2a2a2a;
}

.xcol-tableheader {
  position: absolute;
  top: 0;
  left: 240px;
  width: 240px;
  height: 51px;
  background-color: #d9d9d9;
  border: 1px solid #2a2a2a;
}

.ycol-label-ontable {
  position: absolute;
  top: 12px;
  left: 0;
  width: 240px;
  font-weight: 700;
  color: #000000;
  font-size: 24px;
  text-align: center;
  letter-spacing: 0;
  line-height: normal;
  white-space: nowrap;
}

.label-ontable {
  position: absolute;
  top: 12px;
  left: 240px;
  width: 240px;
  font-weight: 700;
  color: #000000;
  font-size: 24px;
  text-align: center;
  letter-spacing: 0;
  line-height: normal;
  white-space: nowrap;
}

.xcol-label-ontable {
  position: absolute;
  top: 12px;
  left: 480px;
  width: 240px;
  font-weight: 700;
  color: #000000;
  font-size: 24px;
  text-align: center;
  letter-spacing: 0;
  line-height: normal;
  white-space: nowrap;
}

.data-row {
  margin-left: 475px;
  width: 726px;
  height: 51px;
  position: relative;
  margin-top: -1px;
}

.data-cell {
  position: absolute;
  top: 0;
  width: 240px;
  height: 51px;
  background-color: #ffffff;
  border: 1px solid #2a2a2a;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 400;
  color: #000000;
  font-size: 20px;
}

.data-cell.y-col { left: 0; }
.data-cell.x1-col { left: 240px; }
.data-cell.x2-col { left: 480px; }

.showtable-onlyif {
  margin-left: 1px;
  width: 1683.22px;
  height: 51px;
  position: relative;
  margin-top: 30px;
}

.ycolrank-tableheader {
  position: absolute;
  top: 0;
  left: 0;
  width: 185px;
  height: 51px;
  background-color: #d9d9d9;
  border: 1px solid #2a2a2a;
}

.ycolrank-label {
  position: absolute;
  top: 12px;
  left: 0;
  width: 185px;
  font-weight: 700;
  color: #000000;
  font-size: 24px;
  text-align: center;
  letter-spacing: 0;
  line-height: normal;
  white-space: nowrap;
}

.diff, .ycol-diff, .rankedval, .ycol-diff-xcol, .xcolrank, .xcolrank-2, .ycol-rankedval, .xcol-rankedval {
  position: absolute;
  top: 0;
  width: 185px;
  height: 51px;
  background-color: #d9d9d9;
  border: 1px solid #2a2a2a;
}

.xcolrank { left: 185px; }
.xcolrank-2 { left: 370px; }
.ycol-rankedval { left: 555px; }
.xcol-rankedval { left: 740px; }
.rankedval { left: 925px; }
.ycol-diff-xcol { left: 1110px; }
.ycol-diff { left: 1295px; }
.diff { left: 1480px; }

.label, .xcolrank-label, .ycol-rankedval-label, .rankedval-2, .rankedval-3, .ycol-diff-2, .xcol-diff-xcol, .ycol-diff-3 {
  position: absolute;
  top: 12px;
  width: 185px;
  font-weight: 700;
  color: #000000;
  font-size: 24px;
  text-align: center;
  letter-spacing: 0;
  line-height: normal;
  white-space: nowrap;
}

.label { left: 185px; }
.xcolrank-label { left: 370px; }
.ycol-rankedval-label { left: 555px; }
.rankedval-2 { left: 740px; }
.rankedval-3 { left: 925px; }
.ycol-diff-2 { left: 1110px; }
.ycol-diff-3 { left: 1295px; }
.xcol-diff-xcol { left: 1480px; }

.rank-row {
  margin-left: 1px;
  width: 1683.22px;
  height: 51px;
  position: relative;
  margin-top: -1px;
}

.rank-cell {
  position: absolute;
  top: 0;
  width: 185px;
  height: 51px;
  background-color: #ffffff;
  border: 1px solid #2a2a2a;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 400;
  color: #000000;
  font-size: 18px;
}

.rank-cell.y-col { left: 0; }
.rank-cell.x1-col { left: 185px; }
.rank-cell.x2-col { left: 370px; }
.rank-cell.ry-col { left: 555px; }
.rank-cell.rx1-col { left: 740px; }
.rank-cell.rx2-col { left: 925px; }
.rank-cell.diff-yx1 { left: 1110px; }
.rank-cell.diff-yx2 { left: 1295px; }
.rank-cell.diff-x1x2 { left: 1480px; }

.showonlyif, .showonlyif-2 {
  width: 729px;
  height: 145px;
  display: flex;
  flex-direction: column;
  gap: 11px;
  margin-top: 20px;
}

.showonlyif-2 {
  margin-left: 1px;
}

.text-wrapper-4 {
  margin-left: 1px;
  width: 720px;
  height: 28px;
  font-weight: 700;
  color: #000000;
  font-size: 24px;
  letter-spacing: 0;
  line-height: normal;
  white-space: nowrap;
}

.text-wrapper-5 {
  width: 100%;
  height: 28px;
  font-weight: 400;
  color: #000000;
  font-size: 24px;
  letter-spacing: 0;
  line-height: normal;
}

.showonlyif-3 {
  width: 725px;
  height: 67px;
  display: flex;
  flex-direction: column;
  gap: 11px;
  margin-top: 20px;
}
</style>
</head>
<body>
<div class="adstat">
  <p class="text-wrapper">MULTIPLE AND PARTIAL CORRELATION CALCULATOR</p>
  <form method="post">
    <div class="input-fields">
      <div class="partial-or-multiple">
        <p class="correlrel-label">Compute Partial or Multiple Correlation</p>
        <select class="dropdown" name="corr_relation" required>
          <option value="">Select correlation relationship.</option>
          <option value="1" {% if corr_relation=='1' %}selected{% endif %}>Partial Correlation</option>
          <option value="2" {% if corr_relation=='2' %}selected{% endif %}>Multiple Correlation</option>
        </select>
      </div>
      <div class="xcol">
        <p class="p">Input numerical label for first X-column:</p>
        <input type="text" class="input-field" name="colX1_label" placeholder="Enter numerical label here. (e.g. X1 = 2, X3 = 4)" value="{{ colX1_label }}" required />
      </div>
      <div class="ycolval">
        <p class="p">Input values for first column (Y):</p>
        <input type="text" class="input-field" name="Y_column" placeholder="Enter values here (space-separated)." value="{{ Y_column }}" required />
      </div>
      <div class="compute">
        <button type="submit" class="compute-button">
          <div class="compute-button-label">Compute</div>
        </button>
      </div>
      <div class="xcol-val">
        <p class="p">Input values for third column (X):</p>
        <input type="text" class="input-field" name="X_col2" placeholder="Enter values here (space-separated)." value="{{ X_col2 }}" required />
      </div>
      <div class="pearson-or-rank">
        <p class="correltype-label">Compute using Pearson or Rank Correlation</p>
        <select class="dropdown" name="corr_type" required>
          <option value="">Select correlation type.</option>
          <option value="1" {% if corr_type=='1' %}selected{% endif %}>Pearson Correlation</option>
          <option value="2" {% if corr_type=='2' %}selected{% endif %}>Rank Correlation</option>
        </select>
      </div>
      <div class="xcol-2">
        <p class="p">Input values for second column (X):</p>
        <input type="text" class="input-field" name="X_col1" placeholder="Enter values here (space-separated)." value="{{ X_col1 }}" required />
      </div>
      <div class="xcol-3">
        <p class="p">Input numerical label for second X-column:</p>
        <input type="text" class="input-field" name="colX2_label" placeholder="Enter numerical label here. (e.g. X2 = 3, X3 = 4)" value="{{ colX2_label }}" required />
      </div>
    </div>
  </form>
  
  {% if error %}
  <p class="text-wrapper-5" style="margin: 30px 126px; color: #b00020;">{{ error }}</p>
  {% endif %}

  {% if results %}
  <div class="all-of-these-show-up">
    <div class="showtable-frominput">
      <div class="ycol-tableheader"></div>
      <div class="tableheader"></div>
      <div class="xcol-tableheader"></div>
      <div class="ycol-label-ontable">1</div>
      <div class="label-ontable">{{ colX1_label }}</div>
      <div class="xcol-label-ontable">{{ colX2_label }}</div>
    </div>
    
    {% for i in range(data_length) %}
    <div class="data-row">
      <div class="data-cell y-col">{{ "%.2f"|format(Y_values[i]) }}</div>
      <div class="data-cell x1-col">{{ "%.2f"|format(X1_values[i]) }}</div>
      <div class="data-cell x2-col">{{ "%.2f"|format(X2_values[i]) }}</div>
    </div>
    {% endfor %}
    
    {% if show_rank_table %}
    <div class="showtable-onlyif">
      <div class="ycolrank-tableheader"></div>
      <div class="ycolrank-label">1</div>
      <div class="diff"></div>
      <div class="ycol-diff"></div>
      <div class="rankedval"></div>
      <div class="ycol-diff-xcol"></div>
      <div class="xcolrank"></div>
      <div class="label">{{ colX1_label }}</div>
      <div class="xcolrank-2"></div>
      <div class="xcolrank-label">{{ colX2_label }}</div>
      <div class="ycol-rankedval"></div>
      <div class="ycol-rankedval-label">R1</div>
      <div class="xcol-rankedval"></div>
      <div class="rankedval-2">R{{ colX1_label }}</div>
      <div class="rankedval-3">R{{ colX2_label }}</div>
      <div class="ycol-diff-2">(R1 - R{{ colX1_label }})^2</div>
      <div class="xcol-diff-xcol">(R{{ colX1_label }} - R{{ colX2_label }})^2</div>
      <div class="ycol-diff-3">(R1 - R{{ colX2_label }})^2</div>
    </div>
    
    {% for i in range(data_length) %}
    <div class="rank-row">
      <div class="rank-cell y-col">{{ "%.2f"|format(Y_values[i]) }}</div>
      <div class="rank-cell x1-col">{{ "%.2f"|format(X1_values[i]) }}</div>
      <div class="rank-cell x2-col">{{ "%.2f"|format(X2_values[i]) }}</div>
      <div class="rank-cell ry-col">{{ "%.2f"|format(Ry[i]) }}</div>
      <div class="rank-cell rx1-col">{{ "%.2f"|format(Rx1[i]) }}</div>
      <div class="rank-cell rx2-col">{{ "%.2f"|format(Rx2[i]) }}</div>
      <div class="rank-cell diff-yx1">{{ "%.2f"|format(diff_yx1[i]) }}</div>
      <div class="rank-cell diff-yx2">{{ "%.2f"|format(diff_yx2[i]) }}</div>
      <div class="rank-cell diff-x1x2">{{ "%.2f"|format(diff_x1x2[i]) }}</div>
    </div>
    {% endfor %}
    {% endif %}
    
    {% if show_pearson %}
    <div class="showonlyif">
      <div class="text-wrapper-4">Pearson Correlation Computations:</div>
      <div class="text-wrapper-5">r1{{ colX1_label }} = {{ "%.2f"|format(pearson_yx1) }} ({{ get_interpretation(pearson_yx1) }})</div>
      <div class="text-wrapper-5">r1{{ colX2_label }} = {{ "%.2f"|format(pearson_yx2) }} ({{ get_interpretation(pearson_yx2) }})</div>
      <div class="text-wrapper-5">r{{ colX1_label }}{{ colX2_label }} = {{ "%.2f"|format(pearson_x1x2) }} ({{ get_interpretation(pearson_x1x2) }})</div>
    </div>
    {% endif %}
    
    {% if show_rank %}
    <div class="showonlyif-2">
      <div class="text-wrapper-4">Rank Correlation Computations:</div>
      <div class="text-wrapper-5">r1{{ colX1_label }} = {{ "%.2f"|format(rank_yx1) }} ({{ get_interpretation(rank_yx1) }})</div>
      <div class="text-wrapper-5">r1{{ colX2_label }} = {{ "%.2f"|format(rank_yx2) }} ({{ get_interpretation(rank_yx2) }})</div>
      <div class="text-wrapper-5">r{{ colX1_label }}{{ colX2_label }} = {{ "%.2f"|format(rank_x1x2) }} ({{ get_interpretation(rank_x1x2) }})</div>
    </div>
    {% endif %}
    
    {% if show_partial %}
    <div class="showonlyif-3">
      <div class="text-wrapper-4">Partial Correlation Computation:</div>
      <div class="text-wrapper-5">r1{{ colX1_label }}.{{ colX2_label }} = {{ "%.2f"|format(partial_result) }}</div>
    </div>
    {% endif %}
    
    {% if show_multiple %}
    <div class="showonlyif-3">
      <div class="text-wrapper-4">Multiple Correlation Computation:</div>
      <div class="text-wrapper-5">R1.{{ colX1_label }}{{ colX2_label }} = {{ "%.2f"|format(multiple_result) }}</div>
    </div>
    {% endif %}
    
    {% if interpretation %}
    <div class="showonlyif-3">
      <div class="text-wrapper-4">Interpretation:</div>
      <div class="text-wrapper-5">{{ interpretation }}</div>
    </div>
    {% endif %}
  </div>
  {% endif %}
</div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def index():
    context = {
        'results': None,
        'error': None,
        'colX1_label': '',
        'colX2_label': '',
        'Y_column': '',
        'X_col1': '',
        'X_col2': '',
        'corr_type': '',
        'corr_relation': '',
        'show_rank_table': False,
        'show_pearson': False,
        'show_rank': False,
        'show_partial': False,
        'show_multiple': False,
        'interpretation': None
    }

    if request.method == "POST":
        try:
            colX1_label = request.form["colX1_label"]
            colX2_label = request.form["colX2_label"]
            Y_column = [float(x) for x in request.form["Y_column"].split()]
            X_col1 = [float(x) for x in request.form["X_col1"].split()]
            X_col2 = [float(x) for x in request.form["X_col2"].split()]
            corr_type = request.form["corr_type"]
            corr_relation = request.form["corr_relation"]

            n = len(Y_column)

            if not (n == len(X_col1) == len(X_col2)):
                raise ValueError("All three columns must have the same number of values.")
            if n < 3:
                raise ValueError("Enter at least 3 values per column.")

            context.update({
                'results': True,
                'colX1_label': colX1_label,
                'colX2_label': colX2_label,
                'Y_column': " ".join(map(str, Y_column)),
                'X_col1': " ".join(map(str, X_col1)),
                'X_col2': " ".join(map(str, X_col2)),
                'corr_type': corr_type,
                'corr_relation': corr_relation,
                'Y_values': Y_column,
                'X1_values': X_col1,
                'X2_values': X_col2,
                'data_length': n
            })

            final_correlation = None

            #pearson formula
            if corr_type == "1":
                Product_YX1 = [Y_column[i] * X_col1[i] for i in range(n)]
                numerator = (n * sum_values(Product_YX1)) - (sum_values(Y_column) * sum_values(X_col1))
                denominator = math.sqrt(((n * sum_values([x * x for x in X_col1])) - power(sum_values(X_col1), 2)) *
                                        ((n * sum_values([y * y for y in Y_column])) - power(sum_values(Y_column), 2)))
                pearson_yx1 = numerator / denominator

                Product_YX2 = [Y_column[i] * X_col2[i] for i in range(n)]
                numerator = (n * sum_values(Product_YX2)) - (sum_values(Y_column) * sum_values(X_col2))
                denominator = math.sqrt(((n * sum_values([x * x for x in X_col2])) - power(sum_values(X_col2), 2)) *
                                        ((n * sum_values([y * y for y in Y_column])) - power(sum_values(Y_column), 2)))
                pearson_yx2 = numerator / denominator

                Product_X1X2 = [X_col1[i] * X_col2[i] for i in range(n)]
                numerator = (n * sum_values(Product_X1X2)) - (sum_values(X_col1) * sum_values(X_col2))
                denominator = math.sqrt(((n * sum_values([x * x for x in X_col1])) - power(sum_values(X_col1), 2)) *
                                        ((n * sum_values([x * x for x in X_col2])) - power(sum_values(X_col2), 2)))
                pearson_x1x2 = numerator / denominator

                context.update({
                    'show_pearson': True,

                    'pearson_yx1': pearson_yx1,
                    'pearson_yx1_interpret': get_interpretation(pearson_yx1),

                    'pearson_yx2': pearson_yx2,
                    'pearson_yx2_interpret': get_interpretation(pearson_yx2),

                    'pearson_x1x2': pearson_x1x2,
                    'pearson_x1x2_interpret': get_interpretation(pearson_x1x2)
                })

                #pearson partial
                if corr_relation == "1":
                    numerator = pearson_yx1 - (pearson_yx2 * pearson_x1x2)
                    denominator = math.sqrt((1 - power(pearson_yx2, 2)) * (1 - power(pearson_x1x2, 2)))
                    pearson_partial = numerator / denominator
                    final_correlation = pearson_partial
                    context.update({
                        'show_partial': True,
                        'partial_result': pearson_partial
                    })

                #pearson multiple
                elif corr_relation == "2":
                    numerator = (power(pearson_yx1, 2) + power(pearson_yx2, 2)) - (2 * pearson_yx1 * pearson_yx2 * pearson_x1x2)
                    denominator = 1 - power(pearson_x1x2, 2)
                    pearson_multiple = math.sqrt(numerator / denominator)
                    final_correlation = pearson_multiple
                    context.update({
                        'show_multiple': True,
                        'multiple_result': pearson_multiple
                    })

            #rank formula
            elif corr_type == "2":
                #columns ng ry rx1 rx2
                Ry = [rank_avg(Y_column[i], Y_column, True) for i in range(n)]
                Rx1 = [rank_avg(X_col1[i], X_col1, True) for i in range(n)]
                Rx2 = [rank_avg(X_col2[i], X_col2, True) for i in range(n)]

                #diff columns para macompute sa formula
                DiffSq_Ry_Rx1 = [(Ry[i] - Rx1[i]) ** 2 for i in range(n)]
                DiffSq_Ry_Rx2 = [(Ry[i] - Rx2[i]) ** 2 for i in range(n)]
                DiffSq_Rx1_Rx2 = [(Rx1[i] - Rx2[i]) ** 2 for i in range(n)]

                #yung mismong formula
                numerator = 6 * sum_values(DiffSq_Ry_Rx1)
                denominator = n * (power(n, 2) - 1)
                rank_yx1 = 1 - numerator / denominator

                numerator = 6 * sum_values(DiffSq_Ry_Rx2)
                denominator = n * (power(n, 2) - 1)
                rank_yx2 = 1 - numerator / denominator

                numerator = 6 * sum_values(DiffSq_Rx1_Rx2)
                denominator = n * (power(n, 2) - 1)
                rank_x1x2 = 1 - numerator / denominator

                context.update({
                    'show_rank_table': True,
                    'show_rank': True,

                    'Ry': Ry,
                    'Rx1': Rx1,
                    'Rx2': Rx2,

                    'diff_yx1': DiffSq_Ry_Rx1,
                    'diff_yx2': DiffSq_Ry_Rx2,
                    'diff_x1x2': DiffSq_Rx1_Rx2,

                    'rank_yx1': rank_yx1,
                    'rank_yx1_interpret': get_interpretation(rank_yx1),

                    'rank_yx2': rank_yx2,
                    'rank_yx2_interpret': get_interpretation(rank_yx2),

                    'rank_x1x2': rank_x1x2,
                    'rank_x1x2_interpret': get_interpretation(rank_x1x2)
                })

                #rank partial
                if corr_relation == "1":
                    numerator = rank_yx1 - (rank_yx2 * rank_x1x2)
                    denominator = math.sqrt((1 - power(rank_yx2, 2)) * (1 - power(rank_x1x2, 2)))
                    rank_partial = numerator / denominator
                    final_correlation = rank_partial
                    context.update({
                        'show_partial': True,
                        'partial_result': rank_partial
                    })

                #rank multiple
                elif corr_relation == "2":
                    numerator = (power(rank_yx1, 2) + power(rank_yx2, 2)) - (2 * rank_yx1 * rank_yx2 * rank_x1x2)
                    denominator = 1 - power(rank_x1x2, 2)
                    rank_multiple = math.sqrt(numerator / denominator)
                    final_correlation = rank_multiple
                    context.update({
                        'show_multiple': True,
                        'multiple_result': rank_multiple
                    })

            if final_correlation is not None:
              is_multiple = (corr_relation == "2")
              context['interpretation'] = get_interpretation(final_correlation, multiple=is_multiple)

        except Exception as e:
            context.update({
                'results': None,
                'error': f"Error: {e}",
                'colX1_label': request.form.get("colX1_label", ""),
                'colX2_label': request.form.get("colX2_label", ""),
                'Y_column': request.form.get("Y_column", ""),
                'X_col1': request.form.get("X_col1", ""),
                'X_col2': request.form.get("X_col2", ""),
                'corr_type': request.form.get("corr_type", ""),
                'corr_relation': request.form.get("corr_relation", "")
            })

    return render_template_string(
      html_template,
      get_interpretation=get_interpretation,
      **context
    )

if __name__ == "__main__":
    app.run(port=5000)