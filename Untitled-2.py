<!DOCTYPE html>
<html>
<head>
<title>Pricing Cards</title>
<style>
body {
  font-family: Arial;
  text-align: center;
}

.container {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
}

.card {
  border: 1px solid #ccc;
  padding: 20px;
  margin: 10px;
  width: 250px;
}

.popular {
  border: 2px solid blue;
}

button {
  padding: 10px;
  background-color: #28A745;
  color: white;
  border: none;
  cursor: pointer;
}

@media(max-width:768px){
  .container {
    flex-direction: column;
    align-items: center;
  }
}
</style>
</head>

<body>

<h2>Pricing Plans</h2>

<label>
<input type="checkbox" id="toggle"> Annual Pricing
</label>

<div class="container">

<div class="card">
<h3>Basic</h3>
<p class="price" data-month="10" data-year="100">$10</p>
<ul>
<li>Feature 1</li>
<li>Feature 2</li>
<li>Feature 3</li>
<li>Feature 4</li>
</ul>
<button>Buy Now</button>
</div>

<div class="card popular">
<h3>Pro (Most Popular)</h3>
<p class="price" data-month="20" data-year="200">$20</p>
<ul>
<li>Feature 1</li>
<li>Feature 2</li>
<li>Feature 3</li>
<li>Feature 4</li>
</ul>
<button>Buy Now</button>
</div>

<div class="card">
<h3>Premium</h3>
<p class="price" data-month="30" data-year="300">$30</p>
<ul>
<li>Feature 1</li>
<li>Feature 2</li>
<li>Feature 3</li>
<li>Feature 4</li>
</ul>
<button>Buy Now</button>
</div>

</div>

<script>
document.getElementById("toggle").addEventListener("change", function() {
  let prices = document.querySelectorAll(".price");

  prices.forEach(p => {
    if(this.checked){
      p.textContent = "$" + p.dataset.year;
    } else {
      p.textContent = "$" + p.dataset.month;
    }
  });
});
</script>

</body>
</html>