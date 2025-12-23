async function loadOrders() {
  const res = await fetch("http://127.0.0.1:8002/orders");
  const orders = await res.json();

  const list = document.getElementById("orders");
  list.innerHTML = "";

  orders.forEach(o => {
    const li = document.createElement("li");
    li.innerText = `Order ${o.id} - Status: ${o.status}`;
    list.appendChild(li);
  });
}

setInterval(loadOrders, 2000);
