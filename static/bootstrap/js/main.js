// document.addEventListener("DOMContentLoaded", () => {
//   const myAccordionItems = document.querySelectorAll(".my-accordion-item");

//   myAccordionItems.forEach((item) => {
//     const header = item.querySelector(".my-accordion-header");
//     const content = item.querySelector(".my-accordion-content");
//     header.addEventListener('click', () => {
//       const isActive = item.classList.contains('active');
//       if (isActive) {
//         item.classList.remove('active');
//         header.classList.remove('active');
//         return
//       }
//       myAccordionItems.forEach((otherItem) => {
//         otherItem.classList.remove('active');
//         const otherHeader = otherItem.querySelector('.my-accordion-header');
//         if (otherHeader) otherHeader.classList.remove('active');
//       });
//       item.classList.add('active')
//       header.classList.add('active')
//     });
//   });
// });

// script for accordion

// Yellow background for institute card
const yellowBg = document.querySelector('.yellow-bg')
if (yellowBg) {
  yellowBg.style.backgroundColor = '#ffaa00';
}

//  vanilla js for dropdown main menu
const menuLink = document.getElementById("#m-link-university");
const univerMenu = document.getElementById("#univer-menu");

const menuLinkEdu = document.getElementById("#m-link-education");
const eduMenu = document.getElementById("#edu-menu");

const menuLinkSci = document.getElementById("#m-link-science");
const sciMenu = document.getElementById("#sci-menu");

function menuOpen() {
  univerMenu.classList.toggle("d-none");
}

function menuOpenEdu() {
  eduMenu.classList.toggle("d-none");
}

function menuOpenSci() {
  sciMenu.classList.toggle("d-none");
}

menuLink.addEventListener("click", menuOpen);
univerMenu.addEventListener("mouseleave", menuOpen);

menuLinkEdu.addEventListener("click", menuOpenEdu);
eduMenu.addEventListener("mouseleave", menuOpenEdu);

menuLinkSci.addEventListener("click", menuOpenSci);
sciMenu.addEventListener("mouseleave", menuOpenSci);

// jquery for counter

function visible(partial) {
  var $t = partial,
    $w = jQuery(window),
    viewTop = $w.scrollTop(),
    viewBottom = viewTop + $w.height(),
    _top = $t.offset().top,
    _bottom = _top + $t.height(),
    compareTop = partial === true ? _bottom : _top,
    compareBottom = partial === true ? _top : _bottom;
  return (
    compareBottom <= viewBottom && compareTop >= viewTop && $t.is(":visible")
  );
}

function startCounter() {
  if ($(".counter").hasClass("counter-loaded")) return;
  $(".counter").addClass("counter-loaded");
  $(".counter").each(function () {
    var $this = $(this);
    jQuery({ Counter: 0 }).animate(
      { Counter: $this.text() },
      {
        duration: 2000,
        easing: "swing",
        step: function () {
          $this.text(Math.ceil(this.Counter));
        },
      }
    );
  });
}

$(document).ready(function () {
  // Check if the counter section is visible on page load
  if (visible($(".counter"))) {
    startCounter();
  }

  // Also start the counter on scroll if it becomes visible
  $(window).scroll(function () {
    if (visible($(".counter"))) {
      startCounter();
    }
  });
});


// Play video script

const vid = document.getElementById('#vid_1');
const btnPlay = document.getElementById('#btnPlay1');
const hideElems = document.querySelectorAll('.videoverlay')

if (btnPlay) {
  btnPlay.addEventListener('click', () => {
  hideElems.forEach(hideElem => hideElem.classList.add('d-none'));
  vid.src += '&autoplay=1'
})
}

// carousel jquery antiterror 

const antiterror_carousel = document.getElementById('antiterror_carousel')
const antiterror_carousel_2 = document.getElementById('antiterror_carousel_2')
if (antiterror_carousel) {
  $("#antiterror_carousel").owlCarousel({
  itemsCustom: [
    [0, 1],
    [300, 1],
    [700, 2],
    [950, 2],
    [1200, 3],
  ],
});
}

if (antiterror_carousel_2) {
  $("#antiterror_carousel_2").owlCarousel({
  itemsCustom: [
    [0, 1],
    [300, 1],
    [700, 2],
    [950, 2],
    [1200, 3],
  ],
});
}


$(document).ready(function(){
  $('#cpp_carousel').owlCarousel({
    loop:true,
    margin:40,
    nav:true,
    dots: false,
    autoplay:true,
    autoplayTimeout:3000,
    autoplayHoverPause:true,
    smartSpeed: 1500,
    navText: [
      '<svg width="24" height="24"><path d="M15 3l-9 9 9 9" fill="none" stroke="#ffffff" stroke-width="2"/></svg>',
      '<svg width="24" height="24"><path d="M9 3l9 9-9 9" fill="none" stroke="#ffffff" stroke-width="2"/></svg>'
    ],
    responsive:{
        0:{
            items:1
        },
        600:{
            items:3
        },
        1000:{
            items:3
        }
    }
})
});

$(document).ready(function(){
  $('#cpp_carousel_2').owlCarousel({
    items: 2,
    loop:false,
    margin:20,
    nav:true,
    dots: false,
    autoplay:false,
    navText: [
      '<svg width="24" height="24"><path d="M15 3l-9 9 9 9" fill="none" stroke="#ffffff" stroke-width="2"/></svg>',
      '<svg width="24" height="24"><path d="M9 3l9 9-9 9" fill="none" stroke="#ffffff" stroke-width="2"/></svg>'
    ],
})
});

$(document).ready(function(){
  $('#rector_page_news_carousel').owlCarousel({
    items: 3,
    loop:false,
    margin:40,
    nav:true,
    dots: false,
    autoplay:false,
    navText: [
      '<svg width="24" height="24"><path d="M15 3l-9 9 9 9" fill="none" stroke="#ffffff" stroke-width="2"/></svg>',
      '<svg width="24" height="24"><path d="M9 3l9 9-9 9" fill="none" stroke="#ffffff" stroke-width="2"/></svg>'
    ],
})
});

$(document).ready(function(){
  $('#teatr_grani_carousel').owlCarousel({
    items: 4,
    loop:false,
    margin:40,
    nav:true,
    dots: false,
    autoplay:false,
    navText: [
      '<svg width="24" height="24"><path d="M15 3l-9 9 9 9" fill="none" stroke="#ffffff" stroke-width="2"/></svg>',
      '<svg width="24" height="24"><path d="M9 3l9 9-9 9" fill="none" stroke="#ffffff" stroke-width="2"/></svg>'
    ],
})
});

$(document).ready(function(){
  $('#man_carousel').owlCarousel({
    items: 4,
    loop:false,
    margin:40,
    nav:true,
    dots: false,
    autoplay:false,
    navText: [
      '<svg width="24" height="24"><path d="M15 3l-9 9 9 9" fill="none" stroke="#ffffff" stroke-width="2"/></svg>',
      '<svg width="24" height="24"><path d="M9 3l9 9-9 9" fill="none" stroke="#ffffff" stroke-width="2"/></svg>'
    ],
})
});

$(document).ready(function(){
  $('#man_news_carousel').owlCarousel({
    items: 4,
    loop:false,
    margin:40,
    nav:true,
    dots: false,
    autoplay:false,
    navText: [
      '<svg width="24" height="24"><path d="M15 3l-9 9 9 9" fill="none" stroke="#ffffff" stroke-width="2"/></svg>',
      '<svg width="24" height="24"><path d="M9 3l9 9-9 9" fill="none" stroke="#ffffff" stroke-width="2"/></svg>'
    ],
})
});

