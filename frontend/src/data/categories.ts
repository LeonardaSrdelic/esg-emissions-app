export const CATEGORIES = [
  {
    group: "Scope 1 \u2013 stacionarna i mobilna izgaranja",
    items: [
      { label_hr: "Prirodni plin za grijanje", value: "natural_gas", scope: 1, unit: "m3" },
      { label_hr: "Lo\u017e ulje", value: "heating_oil", scope: 1, unit: "l" },
      { label_hr: "UTE plin (LPG)", value: "lpg", scope: 1, unit: "kg" },
      { label_hr: "Slu\u017ebena vozila benzin", value: "company_car_petrol", scope: 1, unit: "l" },
      { label_hr: "Slu\u017ebena vozila dizel", value: "company_car_diesel", scope: 1, unit: "l" },
      { label_hr: "Slu\u017ebena vozila CNG", value: "company_car_cng", scope: 1, unit: "kg" }
    ]
  },
  {
    group: "Scope 2 \u2013 kupljena energija",
    items: [
      { label_hr: "Elektri\u010dna energija", value: "electricity", scope: 2, unit: "kWh" },
      { label_hr: "Toplinska energija iz mre\u017ee", value: "district_heating", scope: 2, unit: "kWh" }
    ]
  },
  {
    group: "Scope 3 \u2013 neizravne emisije",
    items: [
      { label_hr: "Slu\u017ebena putovanja autom", value: "business_travel_car", scope: 3, unit: "km" },
      { label_hr: "Letovi kratke udaljenosti", value: "business_travel_air_short", scope: 3, unit: "km" },
      { label_hr: "Letovi duge udaljenosti", value: "business_travel_air_long", scope: 3, unit: "km" },
      { label_hr: "Putovanja zaposlenika na posao", value: "commuting", scope: 3, unit: "km" },
      { label_hr: "Mije\u0161ani komunalni otpad", value: "waste_mixed", scope: 3, unit: "kg" },
      { label_hr: "Otpadni papir i karton", value: "waste_paper", scope: 3, unit: "kg" },
      { label_hr: "Nabava robe i materijala (generi\u010dki)", value: "purchased_goods_generic", scope: 3, unit: "kg" }
    ]
  }
];
