(function(){
  var C=window.DDC_CONFIG||{},d=document,$=function(s,r){
    return(r||d).querySelector(s)
  },$$=function(s,r){
    return[].slice.call((r||d).querySelectorAll(s))
  };
  $$('[data-cfg]').forEach(function(el){
    var v=C[el.dataset.cfg];
    if(v)el.textContent=v
  });
  /* Email: phones open the mail app, computers open a Gmail compose window */
  var mobile=/Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent);
  function mailLink(a){
    if(mobile)a.href='mailto:'+(C.email||'');
    else{
      a.href='https://mail.google.com/mail/?view=cm&fs=1&to='+encodeURIComponent(C.email||'');
      a.target='_blank';
      a.rel='noopener'
    }
  }
  $$('[data-mail]').forEach(mailLink);
  /* make the written phone number and email address clickable */
  var tel='tel:'+(C.phone||'').replace(/[^\d+]/g,'');
  $$('[data-cfg="phone"],[data-cfg="email"]').forEach(function(el){
    var a=d.createElement('a');
    a.className='cfg-link';
    a.textContent=el.textContent.trim();
    if(el.dataset.cfg==='phone')a.href=tel;
    else mailLink(a);
    el.textContent='';
    el.appendChild(a)
  });
  /* call button under the mail button */
  if($('.soc2[data-mail]')){
    var c=d.createElement('a');
    c.className='soc2 callfab';
    c.href=tel;
    c.setAttribute('aria-label','Call '+(C.phone||''));
    c.innerHTML='<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>';
    $('.soc2[data-mail]').insertAdjacentElement('afterend',c)
  }
  /* Brand logo marquee: copy the list once so the loop never has a gap */
  $$('.lm-track').forEach(function(t) {
    var s = t.querySelector('.lm-set');
    if (!s || t.children.length > 1) return;
    var c = s.cloneNode(true);
    c.setAttribute('aria-hidden', 'true');
    [].forEach.call(c.querySelectorAll('img'), function(i) { i.alt = ''; });
    t.appendChild(c);
  });
  $$('[data-social]').forEach(function(a) {
    var u = C[a.dataset.social];
    if (u) a.href = u;
    else a.addEventListener('click', function(e) {
      e.preventDefault();
      alert('Add your ' + a.dataset.social + ' link in assets/js/config.js');
    });
  });
  $$('[data-map]').forEach(function(a){
    if(C.mapLink){
      a.href=C.mapLink;
      a.target='_blank';
      a.rel='noopener'
    }else a.hidden=true
  });
  var y=$('#yr');
  if(y)y.textContent=new Date().getFullYear();
  var ok=/^\d{8,15}$/.test(C.whatsapp||'');
  $$('[data-wa]').forEach(function(a){
    var p=a.dataset.wa,t=p?'Hello Debug Digital Centre (Pvt) Ltd, I am interested in '+p+'. Please share the price, specifications and availability.':'Hello Debug Digital Centre (Pvt) Ltd, I would like to enquire about your machinery.';
    if(ok){
      a.href='https://wa.me/'+C.whatsapp+'?text='+encodeURIComponent(t);
      a.target='_blank';
      a.rel='noopener'
    }else a.addEventListener('click',function(e){
      e.preventDefault();
      alert('WhatsApp number not set yet. Edit assets/js/config.js.')
    })
  });
  var b=$('.burger'),n=$('.nav');
  b.addEventListener('click',function(){
    var o=n.classList.toggle('open');
    b.setAttribute('aria-expanded',o)
  });
  $$('.mtog').forEach(function(t){
    t.addEventListener('click',function(){
      t.parentNode.classList.toggle('show')
    })
  });
  var top=$('.top'),tt=$('.totop');
  addEventListener('scroll',function(){
    top.classList.toggle('stuck',scrollY>20);
    tt.classList.toggle('on',scrollY>600)
  },{passive:true});
  tt.addEventListener('click',function(){
    scrollTo({top:0,behavior:'smooth'})
  });
  var z=$('.zoom'),mi=$('#mainimg');
  if(z){
    z.addEventListener('mousemove',function(e){
      var r=z.getBoundingClientRect();
      mi.style.transformOrigin=((e.clientX-r.left)/r.width*100)+'% '+((e.clientY-r.top)/r.height*100)+'%'
    });
    z.addEventListener('click',function(){
      z.classList.toggle('zoomed')
    });
    $$('.thumbs img').forEach(function(t){
      t.addEventListener('click',function(){
        mi.src=t.src
      })
    })
  }
  var f=$('[data-form]');
  if(f){
    var q=new URLSearchParams(location.search).get('product');
    if(q&&f.product)f.product.value=q;
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var m=$('.msg',f);
      m.className='msg';
      if(!f.checkValidity()){
        m.textContent='Please fill in your name, phone, email and country.';
        m.classList.add('err');
        f.reportValidity();
        return
      }
      var data=new FormData(f);
      if(!C.formEndpoint){
        var to=C.formEmail||C.email;
        var val=function(n){return(data.get(n)||'').toString().trim()};
        var subject=(/\/enquiry(\.html)?$/.test(location.pathname)?'Quotation Request':'Debug Digital Centre Pvt Ltd')+(val('product')?' - '+val('product'):'');
        var body=[['Customer name','name'],['Company name','company'],['Phone number','phone'],['Email address','email'],['Country','country'],['Interested product','product'],['Quantity','quantity']]
          .map(function(x){return x[0]+': '+val(x[1])}).join('\r\n')+'\r\n\r\nMessage:\r\n'+val('message').replace(/\r?\n/g,'\r\n');
        var gmail='https://mail.google.com/mail/?view=cm&fs=1&to='+encodeURIComponent(to)+'&su='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body);
        var mail='mailto:'+to+'?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body);
        var url=mobile?mail:gmail;
        m.innerHTML='Your email is filled in. Press <b>Send</b> to finish. Nothing opened? <a href="'+url+'"'+(mobile?'':' target="_blank" rel="noopener"')+'>Open the email</a>.';
        if(mobile)window.location.href=url;
        else window.open(url,'_blank','noopener');
        return
      }
      fetch(C.formEndpoint,{method:'POST',body:data,headers:{Accept:'application/json'}}).then(function(r){
        if(!r.ok)return r.json().then(function(j){throw j.message});
        m.textContent='Thank you. Your enquiry has been sent.';
        m.classList.add('ok');
        f.reset()
      }).catch(function(err){
        m.textContent=typeof err==='string'?err:'Sending failed. Please try again or contact us by WhatsApp or phone.';
        m.classList.add('err')
      })
    })
  }
  if('IntersectionObserver'in window){
    var io=new IntersectionObserver(function(es){
      es.forEach(function(x){
        if(x.isIntersecting){
          x.target.classList.add('in');
          io.unobserve(x.target)
        }
      })
    });
    $$('.sh,.why>div,.ccard').forEach(function(x){
      x.classList.add('rv');
      io.observe(x)
    })
  }
})();