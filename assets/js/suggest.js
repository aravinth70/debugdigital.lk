/* FILE: suggest.js - type-ahead suggestions in the enquiry form (Country and Interested product).
   Countries come from countries.js; products come from the product list (assets/data/products.json).
   The dropdown itself is built by typeahead.js. Visitors can still type anything that is not in the list. */
(function () {
  var forms = document.querySelectorAll('[data-form]');
  if (!forms.length || !window.DDC_TA) return;

  [].forEach.call(forms, function (f) {
    if (f.country) {
      f.country.setAttribute('placeholder', 'Start typing your country');
      window.DDC_TA.field(f.country, 'country');
    }
    if (f.product) {
      f.product.setAttribute('placeholder', 'Start typing a product or model');
      window.DDC_TA.field(f.product, 'product');
    }
  });
})();
