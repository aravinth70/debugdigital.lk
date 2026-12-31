(function(){
  var P=JSON.parse(localStorage.getItem('ddc_products')||'null')||window.DDC_PRODUCTS,CT=window.DDC_CATEGORIES,$=function(i){
    return document.getElementById(i)
  },ed=-1;
  var cols=['slug','name','model','category','brand','type','config','description','price','image','featured','published'];
  function save(){
    localStorage.setItem('ddc_products',JSON.stringify(P))
  }
  function esc(s){
    return String(s).replace(/[&<>"]/g,function(c){
      return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]
    })
  }
  function list(){
    var q=$('s').value.toLowerCase();
    $('rows').innerHTML=P.map(function(p,i){
      return p.name.toLowerCase().indexOf(q)<0?'':'<tr><td>'+esc(p.name)+'</td><td>'+esc(p.category)+'</td><td>'+(p.featured?'Featured ':'')+(p.published===false?'Hidden':'Published')+'</td><td><button data-e="'+i+'">Edit</button> <button data-d="'+i+'">Delete</button></td></tr>'
    }).join('')
  }
  $('f_category').innerHTML=CT.map(function(c){
    return'<option value="'+c.slug+'">'+esc(c.title)+'</option>'
  }).join('');
  $('rows').addEventListener('click',function(e){
    var t=e.target;
    if(t.dataset.e!==undefined){
      ed=+t.dataset.e;
      var p=P[ed];
      cols.forEach(function(k){
        var f=$('f_'+k);
        if(f.type==='checkbox')f.checked=p[k]!==false&&!!p[k]||(k==='published'&&p[k]!==false);
        else f.value=p[k]||''
      });
      $('form').scrollIntoView()
    }
    if(t.dataset.d!==undefined&&confirm('Delete this product from the working list?')){
      P.splice(+t.dataset.d,1);
      save();
      list()
    }
  });
  $('s').addEventListener('input',list);
  $('new').addEventListener('click',function(){
    ed=-1;
    $('form').reset();
    $('f_published').checked=true
  });
  $('form').addEventListener('submit',function(e){
    e.preventDefault();
    var p={};
    cols.forEach(function(k){
      var f=$('f_'+k);
      p[k]=f.type==='checkbox'?f.checked:f.value.trim()
    });
    if(!p.slug)p.slug=p.name.toLowerCase().replace(/&/g,'and').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
    if(!p.image)p.image='assets/images/products/'+p.slug+'.png';
    if(ed<0)P.push(p);
    else P[ed]=p;
    ed=-1;
    save();
    list();
    $('form').reset();
    $('f_published').checked=true
  });
  function dl(n,t,m){
    var a=document.createElement('a');
    a.href=URL.createObjectURL(new Blob([t],{type:m}));
    a.download=n;
    a.click()
  }
  $('ej').addEventListener('click',function(){
    dl('products.json',JSON.stringify(P,null,1),'application/json')
  });
  $('ec').addEventListener('click',function(){
    var q=function(v){
      return'"'+String(v===undefined?'':v).replace(/"/g,'""')+'"'
    };
    dl('products.csv','\ufeff'+cols.join(',')+'\n'+P.map(function(p){
      return cols.map(function(k){
        return q(p[k])
      }).join(',')
    }).join('\n'),'text/csv')
  });
  $('rs').addEventListener('click',function(){
    if(confirm('Discard local changes?')){
      localStorage.removeItem('ddc_products');
      location.reload()
    }
  });
  list()
})();
