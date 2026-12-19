const cards = [...document.querySelectorAll(".help-card")];
const filters = [...document.querySelectorAll(".filter")];
const search = document.getElementById("search");
const noResults = document.getElementById("noResults");
let active = "All";
function updateCards(){
  const term = search.value.trim().toLowerCase();
  let visible = 0;
  cards.forEach(card=>{
    const categoryMatch = active === "All" || card.dataset.category === active;
    const textMatch = !term || card.dataset.search.includes(term);
    card.hidden = !(categoryMatch && textMatch);
    if(!card.hidden) visible++;
  });
  noResults.hidden = visible !== 0;
}
filters.forEach(btn=>btn.addEventListener("click",()=>{
  filters.forEach(item=>item.classList.toggle("active",item===btn));
  active=btn.dataset.filter; updateCards();
}));
search.addEventListener("input",updateCards);