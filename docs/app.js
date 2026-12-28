"use strict";
const byId = id => document.getElementById(id);
const sliders = Array.from(document.querySelectorAll('input[type=range]'));
const suffix = [" h", "%", ""];
let model;
function redraw() {
  const values = sliders.map((slider,i) => {
    const v = Number(slider.value);
    slider.style.setProperty("--fill", (v-slider.min)/(slider.max-slider.min)*100+"%");
    slider.previousElementSibling.value = v + suffix[i];
    slider.setAttribute("aria-valuetext", v + suffix[i]);
    return v;
  });
  if (!model) return;
  const estimate = model.weights.reduce((n,w,i) => n+w*values[i],model.intercept);
  const delta = estimate - values[2];
  byId("value").textContent=estimate.toFixed(2);
  byId("arc").setAttribute("stroke-dasharray", estimate+" 100");
  byId("change").textContent=Math.abs(delta)<0.005 ? "Same as previous score" :
    Math.abs(delta).toFixed(2)+" marks "+(delta>0?"above":"below")+" previous score";
  byId("hint").textContent="The model’s average error was "+model.regression.mae.toFixed(2)+" marks on the test set.";
  byId("formula").textContent="Score = "+model.intercept.toFixed(5)+model.weights.map((w,i)=>
    " + "+w.toFixed(5)+" × "+["study hours","attendance (%)","previous score"][i]).join("");
}
for(const slider of sliders) slider.oninput=redraw;
byId("reset").onclick=()=>{for(const s of sliders)s.value=s.defaultValue;redraw()};
byId("info").onclick=()=>byId("about").showModal();
byId("close").onclick=()=>byId("about").close();
redraw();
fetch("./model.json").then(r=>{if(!r.ok) throw Error();return r.json()}).then(m=>{model=m;redraw()})
.catch(()=>byId("hint").textContent="Could not load the model. Reload the page using a web server.");
