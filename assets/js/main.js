/* Beth Herndobler — shared interactions */
(function () {
  "use strict";
  var nav = document.getElementById("nav");
  var toggle = document.getElementById("navToggle");
  var links = document.getElementById("navLinks");

  function onScroll(){ if(!nav)return; nav.classList.toggle("is-scrolled", window.scrollY > 60); }
  window.addEventListener("scroll", onScroll, {passive:true}); onScroll();

  if (toggle && links) {
    toggle.addEventListener("click", function(){
      var open = links.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true":"false");
      toggle.setAttribute("aria-label", open ? "Close menu":"Open menu");
    });
    links.addEventListener("click", function(e){
      if (e.target.tagName === "A"){ links.classList.remove("is-open"); toggle.setAttribute("aria-expanded","false"); }
    });
  }

  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window){
    var io = new IntersectionObserver(function(entries){
      entries.forEach(function(en){ if(en.isIntersecting){ en.target.classList.add("is-visible"); io.unobserve(en.target);} });
    }, {threshold:.12, rootMargin:"0px 0px -8% 0px"});
    reveals.forEach(function(el){ io.observe(el); });
  } else { reveals.forEach(function(el){ el.classList.add("is-visible"); }); }

  // newsletter (front-end only — wire to provider, see README)
  document.querySelectorAll("[data-newsletter]").forEach(function(form){
    var note = form.parentNode.querySelector(".form-note");
    form.addEventListener("submit", function(e){
      e.preventDefault();
      var input = form.querySelector("input[type=email]");
      var ok = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test((input.value||"").trim());
      if(!ok){ if(note) note.textContent="Please enter a valid email address."; input.focus(); return; }
      if(note) note.textContent="Thank you — your activation is on its way. \u2728";
      form.reset();
    });
  });

  var y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();
})();
