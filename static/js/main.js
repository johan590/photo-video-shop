// 1. Мобильное меню и фильтры
document.querySelectorAll("[data-toggle]").forEach(b => b.onclick = () => document.querySelector(b.dataset.toggle).classList.toggle("open"));
// 2. Галерея фото
document.querySelectorAll(".thumbs img").forEach(t => t.onclick = () => document.getElementById("main-photo").src = t.src);
// 3. Пересчёт корзины без перезагрузки
document.querySelectorAll("[data-step]").forEach(b => b.onclick = () => {
  const row = b.closest("form"), input = row.querySelector("input[name=quantity]");
  input.value = Math.max(1, Math.min(+input.max || 1, +input.value + +b.dataset.step));
  row.querySelector(".sum").textContent = input.value * row.dataset.price;
  document.getElementById("total").textContent = [...document.querySelectorAll(".sum")].reduce((s, e) => s + +e.textContent, 0);
  fetch(row.action, {method: "POST", body: new FormData(row)});
});
// 4. Подтверждение удаления
document.querySelectorAll("[data-confirm]").forEach(f => f.onsubmit = () => confirm("Удалить запись?"));
