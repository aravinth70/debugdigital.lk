/* Load-more for long product grids (no search/filter UI) */
(function(){
  var g=document.querySelector('[data-grid]'),cards=[].slice.call(g.children),N=12,shown=N,m=document.getElementById('more');
  function run(){
    cards.forEach(function(c,i){
      c.hidden=i>=shown
    });
    m.parentNode.hidden=cards.length<=shown
  }
  m.addEventListener('click',function(){
    shown+=N;
    run()
  });
  run()
})();
