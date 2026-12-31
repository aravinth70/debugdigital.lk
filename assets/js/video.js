/* FILE: video.js - plays the About page video when the play button is clicked.
   The video source is set in assets/js/config.js:  aboutVideo: "https://www.youtube.com/watch?v=XXXXXXXXXXX"
   or a file in your site, e.g.  aboutVideo: "assets/videos/about.mp4"  (mp4 or webm). */
(function() {
  var box = document.querySelector('[data-video]');
  if (!box) return;
  var C = window.DDC_CONFIG || {};
  var btn = box.querySelector('.vplay');
  var note = box.querySelector('.vnote');

  function youtubeId(u) {
    var m = u.match(/(?:youtu\.be\/|v=|embed\/|shorts\/)([\w-]{11})/);
    return m ? m[1] : '';
  }

  btn.addEventListener('click', function() {
    var src = (C.aboutVideo || '').trim();
    if (!src) { note.hidden = false; return; }
    var el, id = youtubeId(src);
    if (id) {
      el = document.createElement('iframe');
      el.src = 'https://www.youtube.com/embed/' + id + '?autoplay=1&rel=0';
      el.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
      el.allowFullscreen = true;
      el.title = 'Debug Digital Centre video';
    } else {
      el = document.createElement('video');
      el.src = src;
      el.controls = true;
      el.autoplay = true;
      el.playsInline = true;
    }
    el.className = 'vmedia';
    box.appendChild(el);
    box.classList.add('playing');
  });
})();
