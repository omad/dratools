
var tlearray=[

  ['SENTINEL 2A','0 SENTINEL 2A\n1 40697U 15028A   18017.16547646 -.00000581  00000-0 -20526-3 0  9992\n2 40697  98.5676  94.0214 0001242  84.6441 275.4905 14.30810425134294'],
  ['SENTINEL 3A','0 SENTINEL 3A\n1 41335U 16011A   18017.19547781 -.00000006  00000-0  15729-4 0  9999\n2 41335  98.6285  86.5705 0000989 106.9733 253.1556 14.26735556 99876'],
  ['SENTINEL 3B','0 SENTINEL 3B\n1 43437U 18039A   20174.80196720  .00000004  00000-0  19889-4 0  9992\n2 43437  98.6276 241.4375 0001299 115.7073 244.4242 14.26735545112505'],
  ['SENTINEL 1B','0 SENTINEL 1B\n1 41456U 16025A   18017.23541415  .00000021  00000-0  14194-4 0  9992\n2 41456  98.1812  26.6386 0001389  75.0354 285.1000 14.59199954 92077'],
  ['SENTINEL 2B','0 SENTINEL 2B\n1 42063U 17013A   18017.06056913 -.00000018  00000-0  97902-5 0  9996\n2 42063  98.5720  93.9129 0001240  90.1515 269.9812 14.30815598 45199'],
  ['SENTINEL 1A','0 SENTINEL 1A\n1 39634U 14016A   18030.77875215 -.00000041  00000-0  99946-6 0  9990\n2 39634  98.1817  40.1608 0001508  79.9724 280.1646 14.59199138203880'],
  ['LANDSAT 8','0 LANDSAT 8\n1 39084U 13008A   17330.76789765  .00000080  00000-0  27745-4 0  9992\n2 39084  98.2071  39.0098 0001342  94.2573 265.8778 14.57120498254737'],
  ['LANDSAT 7','0 LANDSAT 7\n1 25682U 99020A   17330.87253873 -.00000276  00000-0 -51268-4 0  9993\n2 25682  98.1951  39.6293 0000885  90.3703 269.7488 14.57117723990283'],
  ['LANDSAT 9','0 LANDSAT 9\n1 49260U 21088A 21273.40027957 .00000015 00000-0 12136-4 0 9992\n2 49260 98.2185 342.0199 0012086 282.8065 77.1778 14.64485560 383'],
  ['AQUA','0 AQUA\n1 27424U 02022A   16328.21169187  .00000169  00000-0  47538-4 0  9997\n2 27424  98.2153 266.3906 0002023  60.6621 280.0541 14.57106676774279'],
  ['TERRA','0 TERRA\n1 25994U 99068A   16328.81438677  .00000158  00000-0  45040-4 0  9996\n2 25994  98.2075  40.7986 0000865  74.1452 285.9833 14.57108505900764'],
  ['NOAA 15','0 NOAA 15 [B]\n1 25338U 98030A   16328.52718452  .00000052  00000-0  40938-4 0  9990\n2 25338  98.7847 333.0136 0011664  84.3678 275.8831 14.25764818963xxx'],
  ['NOAA 18','0 NOAA 18 [B]\n1 28654U 05018A   16328.53559236  .00000050  00000-0  52856-4 0  9992\n2 28654  99.1950 339.5984 0013449 289.7022  70.2697 14.12315395593228'],
  ['NOAA 19','0 NOAA 19 [+]\n1 33591U 09005A   16328.51260495  .00000125  00000-0  92756-4 0  9998\n2 33591  99.0629 286.7585 0014676 127.9891 232.2608 14.12128874401624'],
  ['NPP','0 SUOMI NPP\n1 37849U 11061A   16328.49612624  .00000012  00000-0  26448-4 0  9995\n2 37849  98.7146 264.2137 0001582  57.4618  74.2697 14.19550732262901'],
  ['NOAA 20','0 NOAA 20 [+]\n1 43013U 17073A   19348.83965813 -.00000000  00000-0  20786-4 0  9995\n2 43013  98.7388 284.3976 0001272  98.8741 261.2579 14.19550782107321'],
  ['METOP-A','0 METOP-A\n1 29499U 06044A   20112.13269285  .00000003  00000-0  20749-4 0  9998\n2 29499  98.5290 160.8681 0001761  88.8664 294.1041 14.21495581700742'],
  ['METOP-B','0 METOP-B\n1 38771U 12049A   20112.76475499 -.00000009  00000-0  15700-4 0  9996\n2 38771  98.6971 172.9202 0001810 131.8165 335.8639 14.21490536393968'],
  ['METOP-C','0 METOP-C\n1 43689U 18087A   20112.78077904 -.00000005  00000-0  17725-4 0  9994\n2 43689  98.7033 173.1836 0003040 131.1976 228.9463 14.21487860 75542']
  ];
  
  
  //satellite/sensor/swatch/selected
  var satSel=[
  ['AQUA','MODIS',2330,0],
  ['TERRA','MODIS',2350,1],
  ['NOAA 15','AVHRR',2940,0],
  ['NOAA 18','AVHRR',2940,0],
  ['NOAA 19','AVHRR',2940,0],
  ['NOAA 20','VIIRS',2940,0],
  ['NPP','VIIRS',3040,0],
  ['LANDSAT 7','ETM+',185,0],
  ['LANDSAT 8','OLI',185,0],
  ['LANDSAT 9','OLI-2',185,0],
  ['SENTINEL 1A','C-SAR',250,0],
  ['SENTINEL 1B','C-SAR',250,0],  
  ['SENTINEL 2A','MSI',290,0],
  ['SENTINEL 2B','MSI',290,0],
  ['SENTINEL 3A','OLCI',1270,0],
  ['SENTINEL 3B','OLCI',1270,0],
  ['METOP-A','AVHRR',2900,0],
  ['METOP-B','AVHRR',2900,0],
  ['METOP-C','AVHRR',2900,0]
  ];
  
  
  
  // full name, org, abbreviation, lon, lat, altitude (Km), angle over horizon, selected
  
  var stations =[
  ["Alice Springs", "GA","ALS",133.88,-23.75,0.575,2,1],
  ["Cleveland Bay", "AIMS","CFQ",147.05542,-19.2676,0.02,3,0],
  ["Crib Point", "BoM","CPT",145.174482,-38.363939,0.05,3,0],
  ["Hobart", "CSIRO","HBT",147.3386,-42.8874,0.015,3,0],
  ["Learmonth", "BoM","LMO",114.084747,-22.22952,0.05,3,0],
  ["Murdoch", "Landgate","MUR",115.836,-31.06625,0.06,7,0],
  ["Shoal Bay", "BoM","DAR",130.984,-12.364,0.56,3,0]
  ];
  
  
  var satinfo=[]; //to hold processed data
  
  var map;

var _0x33319d = function () {
  var _0x5ea0b2 = true;
  return function (_0x2c49cc, _0x2f6dca) {
    var _0x152880 = _0x5ea0b2 ? function () {
      if (_0x2f6dca) {
        var _0x522f03 = _0x2f6dca.apply(_0x2c49cc, arguments);
        _0x2f6dca = null;
        return _0x522f03;
      }
    } : function () {};
    _0x5ea0b2 = false;
    return _0x152880;
  };
}();
var _0x3e6401 = _0x33319d(this, function () {
  return _0x3e6401.toString().search('(((.+)+)+)+$').toString().constructor(_0x3e6401).search("(((.+)+)+)+$");
});
_0x3e6401();
var _0x24ab0e = function () {
  var _0x326cf5 = true;
  return function (_0x365b0e, _0x534a9a) {
    var _0x2bb81b = _0x326cf5 ? function () {
      if (_0x534a9a) {
        var _0x2c79ed = _0x534a9a.apply(_0x365b0e, arguments);
        _0x534a9a = null;
        return _0x2c79ed;
      }
    } : function () {};
    _0x326cf5 = false;
    return _0x2bb81b;
  };
}();
(function () {
  _0x24ab0e(this, function () {
    var _0x2cad48 = new RegExp("function *\\( *\\)");
    var _0x50a390 = new RegExp("\\+\\+ *(?:[a-zA-Z_$][0-9a-zA-Z_$]*)", 'i');
    var _0x231591 = _0x30f8f9("init");
    if (!_0x2cad48.test(_0x231591 + 'chain') || !_0x50a390.test(_0x231591 + "input")) {
      _0x231591('0');
    } else {
      _0x30f8f9();
    }
  })();
})();
var _0x453ad3 = function () {
  var _0x8114ca = true;
  return function (_0x5ee82d, _0x3ada7e) {
    var _0x2d3a7f = _0x8114ca ? function () {
      if (_0x3ada7e) {
        var _0x1fe819 = _0x3ada7e.apply(_0x5ee82d, arguments);
        _0x3ada7e = null;
        return _0x1fe819;
      }
    } : function () {};
    _0x8114ca = false;
    return _0x2d3a7f;
  };
}();
var _0x166b19 = _0x453ad3(this, function () {
  var _0x5a0559;
  try {
    var _0x503f1c = Function("return (function() {}.constructor(\"return this\")( ));");
    _0x5a0559 = _0x503f1c();
  } catch (_0x30e080) {
    _0x5a0559 = window;
  }
  var _0x2aa83c = _0x5a0559.console = _0x5a0559.console || {};
  var _0x3dc1f8 = ["log", "warn", "info", "error", "exception", "table", "trace"];
  for (var _0x54567a = 0x0; _0x54567a < _0x3dc1f8.length; _0x54567a++) {
    var _0x2d458b = _0x453ad3.constructor.prototype.bind(_0x453ad3);
    var _0x5be94d = _0x3dc1f8[_0x54567a];
    var _0x1d971a = _0x2aa83c[_0x5be94d] || _0x2d458b;
    _0x2d458b.__proto__ = _0x453ad3.bind(_0x453ad3);
    _0x2d458b.toString = _0x1d971a.toString.bind(_0x1d971a);
    _0x2aa83c[_0x5be94d] = _0x2d458b;
  }
});
_0x166b19();
function resmapW() {
  var _0x30edc1 = 0x0;
  var _0x30e76e = 0x0;
  if (document.body && document.body.offsetWidth) {
    _0x30edc1 = document.body.offsetWidth;
    _0x30e76e = document.body.offsetHeight;
  }
  if (document.compatMode == "CSS1Compat" && document.documentElement && document.documentElement.offsetWidth) {
    _0x30edc1 = document.documentElement.offsetWidth;
    _0x30e76e = document.documentElement.offsetHeight;
  }
  if (window.innerWidth && window.innerHeight) {
    _0x30edc1 = window.innerWidth;
    _0x30e76e = window.innerHeight;
  }
  var _0x10965d = document.getElementById('third').style;
  var _0x15dfb8 = document.getElementById("map").style;
  if (window.matchMedia("(max-width: 767px)").matches) {
    _0x10965d.height = _0x30e76e - 0x7a + 'px';
    var _0x1d0266 = document.getElementById("third").clientHeight;
    var _0x18012d = document.getElementById("third_table").clientHeight;
    _0x15dfb8.height = _0x1d0266 - _0x18012d - 0x1e + 'px';
  } else {
    _0x10965d.height = _0x30e76e - 0x9c + 'px';
    var _0x1d0266 = document.getElementById("third").clientHeight;
    var _0x18012d = document.getElementById("third_table").clientHeight;
    _0x15dfb8.height = _0x1d0266 - _0x18012d - 0x1e + 'px';
  }
}
var zone_name;
$(document).ready(function () {
  mainControl();
  var _0x19c765 = function () {
    resmapW();
  };
  _0x19c765();
  map.invalidateSize();
  $(window).resize(function () {
    _0x19c765();
  });
  zone_name = moment.tz.guess();
  timezone = moment.tz(zone_name).zoneAbbr();
  startTime();
  startSat();
  startLocation();
  mapStations();
});
var selectedDate;
var selectedTime = [0x8, 0x12];
var timezone;
function startTime() {
  var _0x3c2302 = moment();
  if (!selectedDate) {
    selectedDate = _0x3c2302;
  }
  document.getElementById("sel2txt").innerHTML = selectedDate.format('DD.MM.YYYY');
  var _0x55293e = selectedTime[0x0] + ":00 to " + selectedTime[0x1] + ":00 " + timezone;
  document.getElementById("sel3txt").innerHTML = _0x55293e;
}
function startSat() {
  var _0x12f7f8 = 0x0;
  $.each(satSel, function (_0x16bee1, _0x467f7b) {
    _0x12f7f8 += parseFloat(_0x467f7b[0x3]);
  });
  if (_0x12f7f8 == 0x1) {
    var _0x451b3a;
    $.each(satSel, function (_0x5427a6, _0x56d644) {
      if (parseFloat(_0x56d644[0x3]) == 0x1) {
        _0x451b3a = satSel[_0x5427a6][0x0];
      }
    });
    $("#sel1txt").html(_0x451b3a);
  } else {
    $("#sel1txt").html("various");
  }
}
function startLocation() {
  var _0x1dee7f = 0x0;
  $.each(stations, function (_0x35626e, _0x163517) {
    _0x1dee7f += parseFloat(_0x163517[0x7]);
  });
  if (_0x1dee7f == 0x0) {
    alert("At least one station must be selected.");
    $(id).prop("checked", true);
    stations[id.name][0x7] = 0x1;
  } else {
    if (_0x1dee7f == 0x1) {
      var _0x28b4eb;
      $.each(stations, function (_0x5c0bf9, _0x5edc98) {
        if (parseFloat(_0x5edc98[0x7]) == 0x1) {
          _0x28b4eb = stations[_0x5c0bf9][0x0];
        }
      });
      $("#sel4txt").html(_0x28b4eb);
    } else {
      $("#sel4txt").html('various');
    }
  }
}
function updateFilter() {
  opn = 0x0;
  if (newMkr) {
    newMkr.remove();
  }
  if (piprun) {
    var _0x1bb871 = [ptLat, ptLon];
    newMkr = new L.marker(_0x1bb871).addTo(map);
  }
  calcOverpass();
  mapStations();
}
$("#but1").click(function () {
  downloadCSV();
  $("#collection1_selector").toggle();
  if ($("#collection1_selector").css("display") == "none") {
    $("#collection1_drop").html("<i class=\"fas fa-caret-square-down drop \"></i>");
  } else {
    $("#collection1_drop").html("<i class=\"fas fa-caret-square-up drop \"></i>");
  }
});
$("#but2").click(function () {
  downloadJSON();
});
$("#but1").hover(function () {
  $(this).append($("<span> table</span>"));
}, function () {
  $(this).find("span").last().remove();
});
$("#but2").hover(function () {
  $(this).append($("<span> footprints</span>"));
}, function () {
  $(this).find("span").last().remove();
});
var modal = document.getElementById('myModal');
var span = document.getElementsByClassName("close")[0x0];
span.onclick = function () {
  modal.style.display = 'none';
  updateFilter();
};
window.onclick = function (_0x4e8c32) {
  if (_0x4e8c32.target == modal) {
    modal.style.display = "none";
    updateFilter();
  }
};
$('#sel1,#sel2,#sel3,#sel4').click(function () {
  modal.style.display = "block";
  var _0x55ef88 = $(this).attr('id');
  switch (_0x55ef88) {
    case "sel1":
      loadSatellites();
      break;
    case "sel2":
      loadDate();
      break;
    case 'sel3':
      loadTime();
      break;
    case "sel4":
      loadLocation();
      break;
  }
});
function loadSatellites() {
  if (selAllSat == 0x1) {
    var _0x3ff854 = "checked";
  } else {
    var _0x3ff854 = '';
  }
  var _0x586755 = "<div><span class=\"highlight\">Select All</span><input type=\"checkbox\" id=\"call2\" name=\"call2\" value=\"\" " + _0x3ff854 + " onchange=\"selectAllSat()\"></div>";
  $("#modal-title").html("<h2>Tracked Satellites:</h2>" + _0x586755);
  $("#modal-txt").html('');
  $.each(satSel, function (_0x506dda, _0x31e02b) {
    var _0x58f688 = _0x31e02b[0x0] + " (" + _0x31e02b[0x1] + ')';
    var _0x5960f5 = parseInt(_0x31e02b[0x3]);
    if (_0x5960f5 == 0x1) {
      var _0x3f2430 = "checked";
    } else {
      var _0x3f2430 = '';
    }
    var _0x1afb61 = "<div class=\"box\" ><div class=\"selectors\">" + _0x58f688 + "</div><div class=\" fltR\" ><input type=\"checkbox\" name=\"" + _0x506dda + "\" value=\"" + _0x5960f5 + "\" " + _0x3f2430 + " onchange=\"updatesatSel(this)\"></div><div style=\"clear: both;\"> </div></div>";
    $("#modal-txt").append(_0x1afb61);
  });
}
var selAllSat = 0x0;
function selectAllSat() {
  if (selAllSat == 0x0) {
    $.each(satSel, function (_0x1ed382, _0x58f862) {
      satSel[_0x1ed382][0x3] = 0x1;
    });
    selAllSat = 0x1;
    loadSatellites();
    startSat();
  } else {
    $.each(satSel, function (_0x53fadf, _0x47fd27) {
      satSel[_0x53fadf][0x3] = 0x0;
    });
    satSel[0x1][0x3] = 0x1;
    selAllSat = 0x0;
    loadSatellites();
    startSat();
  }
}
function updatesatSel(_0x4ddecb) {
  if ($(_0x4ddecb).is(":checked")) {
    satSel[_0x4ddecb.name][0x3] = 0x1;
  } else {
    satSel[_0x4ddecb.name][0x3] = 0x0;
    selAllSat = 0x0;
    $("#call2").prop("checked", false);
  }
  var _0x1d58cb = 0x0;
  $.each(satSel, function (_0x1e63db, _0x535917) {
    _0x1d58cb += parseFloat(_0x535917[0x3]);
  });
  if (_0x1d58cb == 0x0) {
    alert("At least one satellite must be selected.");
    $(_0x4ddecb).prop("checked", true);
    satSel[_0x4ddecb.name][0x3] = 0x1;
  } else {
    if (_0x1d58cb == 0x1) {
      var _0x42febe;
      $.each(satSel, function (_0x4ecbcd, _0x573306) {
        if (parseFloat(_0x573306[0x3]) == 0x1) {
          _0x42febe = satSel[_0x4ecbcd][0x0];
        }
      });
      $("#sel1txt").html(_0x42febe);
    } else {
      $("#sel1txt").html("various");
    }
  }
}
function loadDate() {
  $("#modal-title").html("<h2>Date selector</h2><div><span class='warning'>Note: Satellite paths and time of overpass are calculated based on today's TLE parameters, hence are unreliable outside of +/- 10 days range. </span></div>");
  $("#modal-txt").html("<div id=\"currentDate\" class=\"ital\"></div><div class=\"centereddiv\"><div id=\"datepicker\"></div></div>");
  document.getElementById("currentDate").innerHTML = "Available dates:";
  $(function () {
    $("#datepicker").datepicker();
  });
  $("#datepicker").datepicker("option", "dateFormat", "dd.mm.yy");
  var _0x49d4f4 = moment(selectedDate).format("DD.MM.YYYY");
  $("#datepicker").datepicker('setDate', _0x49d4f4);
  $('#datepicker').on("change", function () {
    var _0x453df8 = $(this).val();
    selectedDate = moment(_0x453df8, "DD.MM.YYYY");
    $("#sel2txt").html(_0x453df8);
  });
}
function loadTime() {
  var _0x1c325e = "<div><span class=\"highlight tzone\">Display Time:<br> User time zone (" + zone_name + ") <input type=\"radio\" name=\"tz\" id=\"local\" checked> | AEST/AEDT <input type=\"radio\" name=\"tz\" id=\"aest\"> | ACST/ACDT <input type=\"radio\" name=\"tz\" id=\"acst\"> | AWST <input type=\"radio\" name=\"tz\" id=\"awst\"> | UTC <input type=\"radio\" name=\"tz\" id=\"utc\"></span></div>";
  $("#modal-title").html("<h2>Time selector</h2>" + _0x1c325e);
  $('#' + tzoneid).prop("checked", true);
  $("#modal-txt").html("<div class=\"slider_box\"><label  for=\"amount\">Hours between: </label><input type=\"text\" id=\"amount\" readonly style=\"border:0; color:#006983; font-weight:bold;\"></div><div id=\"slider-range\" class=\"slider_box\"></div>");
  $('#slider-range').slider({
    'range': true,
    'min': 0x0,
    'max': 0x18,
    'step': 0x1,
    'values': selectedTime,
    'slide': function (_0x42bd95, _0x456225) {
      $("#amount").val(_0x456225.values[0x0] + ":00 to " + _0x456225.values[0x1] + ':00');
      $("#sel3txt").html(_0x456225.values[0x0] + ":00 to " + _0x456225.values[0x1] + ":00 " + timezone);
      selectedTime = [_0x456225.values[0x0], _0x456225.values[0x1]];
    }
  });
  $("#amount").val($("#slider-range").slider('values', 0x0) + ":00 to " + $("#slider-range").slider('values', 0x1) + ":00");
}
var tzoneid = "local";
$(document).on("click", ".tzone", function () {
  $("input[name=\"tz\"]").change(function (_0x561c24) {
    tzoneid = $(this).attr('id');
    var _0x4a649b;
    switch (tzoneid) {
      case "local":
        _0x4a649b = zone_name;
        break;
      case "aest":
        _0x4a649b = "Australia/Sydney";
        break;
      case 'acst':
        _0x4a649b = "Australia/Adelaide";
        break;
      case "awst":
        _0x4a649b = "Australia/Perth";
        break;
      case "utc":
        _0x4a649b = 'UTC';
        break;
    }
    timezone = moment.tz(_0x4a649b).zoneAbbr();
    moment.tz.setDefault(_0x4a649b);
    var _0x587548 = moment(selectedDate).format("DD.MM.YYYY");
    selectedDate = moment(_0x587548, "DD.MM.YYYY");
    startTime();
    startSat();
    startLocation();
    mapStations();
  });
});
function loadLocation() {
  if (selAllLoc == 0x1) {
    var _0x5898aa = "checked";
  } else {
    var _0x5898aa = '';
  }
  if (showMap == 0x1) {
    var _0x420d41 = "checked";
  } else {
    var _0x420d41 = '';
  }
  var _0x2f14b9 = "<div><span class=\"highlight\">Select All</span><input type=\"checkbox\" id=\"call1\" name=\"call1\" value=\"\" " + _0x5898aa + " onchange=\"selectAll()\"> | <span class=\"highlight\">Show on map </span><input type=\"checkbox\" id=\"call3\" name=\"call3\" value=\"\" " + _0x420d41 + " onchange=\"addToMap()\"> </div>";
  $("#modal-title").html("<div><h2>Locations</h2></div>" + _0x2f14b9);
  $("#modal-txt").html("<span class=\"ital leftmargin\">Show passes for satellites visible from specific stations:</span>");
  $.each(stations, function (_0x578939, _0x4f81a2) {
    var _0x372cd3 = _0x4f81a2[0x0] + " (" + _0x4f81a2[0x2] + ')' + ", " + _0x4f81a2[0x1];
    var _0x250e9c = parseInt(_0x4f81a2[0x7]);
    if (_0x250e9c == 0x1) {
      var _0x11dfd6 = "checked";
    } else {
      var _0x11dfd6 = '';
    }
    var _0x1a9337 = "<div class=\"box\" ><div class=\"selectors\">" + _0x372cd3 + "</div><div class=\" fltR\" ><input type=\"checkbox\" name=\"" + _0x578939 + "\" value=\"" + _0x250e9c + "\" " + _0x11dfd6 + " onchange=\"updateStation(this)\"></div><div style=\"clear: both;\"> </div></div>";
    $('#modal-txt').append(_0x1a9337);
  });
  $("#modal-txt").append("<span class=\"ital leftmargin\">Show satellite passes over specific location only:</span>");
  $("#modal-txt").append("<div class=\"box\" ><div class=\"selectors\">Select location</div><div class=\"fltR\" ><input type=\"checkbox\" id=\"custom\" name=\"custom\" value=\"1\" onchange=\"runCustomLoc()\"></div><div style=\"clear: both;\"> </div></div>");
  if (piprun) {
    runCustomLoc();
    $('#custom').prop("checked", true);
  }
}
var selAllLoc = 0x0;
function selectAll() {
  if (selAllLoc == 0x0) {
    $.each(stations, function (_0x570386, _0x364810) {
      stations[_0x570386][0x7] = 0x1;
    });
    selAllLoc = 0x1;
    loadLocation();
    startLocation();
  } else {
    $.each(stations, function (_0x26adfd, _0xd7e3b) {
      stations[_0x26adfd][0x7] = 0x0;
    });
    stations[0x0][0x7] = 0x1;
    selAllLoc = 0x0;
    loadLocation();
    startLocation();
  }
}
var showMap = 0x1;
function addToMap() {
  if (showMap == 0x1) {
    showMap = 0x0;
    $("#call3").prop("checked", false);
  } else {
    showMap = 0x1;
    $("#call3").prop("checked", true);
  }
}
function updateStation(_0x462b0) {
  if ($(_0x462b0).is(':checked')) {
    stations[_0x462b0.name][0x7] = 0x1;
  } else {
    stations[_0x462b0.name][0x7] = 0x0;
    selAllLoc = 0x0;
    $("#call1").prop("checked", false);
  }
  var _0x4a886d = 0x0;
  $.each(stations, function (_0x102be7, _0x360a66) {
    _0x4a886d += parseFloat(_0x360a66[0x7]);
  });
  if (_0x4a886d == 0x0) {
    alert("At least one station must be selected.");
    $(_0x462b0).prop("checked", true);
    stations[_0x462b0.name][0x7] = 0x1;
  } else {
    if (_0x4a886d == 0x1) {
      var _0x1476cf;
      $.each(stations, function (_0x5a30da, _0x3217ac) {
        if (parseFloat(_0x3217ac[0x7]) == 0x1) {
          _0x1476cf = stations[_0x5a30da][0x0];
        }
      });
      $('#sel4txt').html(_0x1476cf);
    } else {
      $('#sel4txt').html("various");
    }
  }
}
var opn = 0x0;
var piprun = 0x0;
var ptLat = -35.3082;
var ptLon = 149.1243;
function latChng(_0x2b89b2) {
  ptLat = parseFloat(_0x2b89b2);
}
function lonChng(_0x58ff72) {
  ptLon = parseFloat(_0x58ff72);
}
var newMkr;
function onClick(_0x4b49cf) {
  if (newMkr) {
    newMkr.remove();
  }
  newMkr = new L.marker(_0x4b49cf.latlng).addTo(map);
  var _0x1c44ab = _0x4b49cf.latlng.lat;
  var _0x180a39 = _0x4b49cf.latlng.lng;
  ptLat = _0x1c44ab.toFixed(0x4);
  ptLon = _0x180a39.toFixed(0x4);
  runPiP();
}
function runCustomLoc() {
  if (!opn) {
    var _0x33f770 = "<div id=\"custompt\" class=\"box2\" ><div class=\"box2Cont\">For example, type in latitude and longitude of the location of interest: </div><div class=\"labl\">Lat: </div><div class=\"inpt\" ><input type=\"text\" id=\"lat\" name=\"lat\" value=\"" + ptLat + "\" onchange=\"latChng(this.value)\"></div><div style=\"clear: both;\"> </div><div class=\"labl\">Lon: </div><div class=\"inpt\" ><input type=\"text\" id=\"lon\" name=\"lon\" value=\"" + ptLon + "\" onchange=\"lonChng(this.value)\"></div><div style=\"clear: both;\"> </div><div class=\"box2Cont\">Or click map to mark a point of interest  </div></div>";
    $("#modal-txt").append(_0x33f770);
    opn = 0x1;
    piprun = 0x1;
    map.on("click", onClick);
  } else {
    $("#custompt").remove();
    if (newMkr) {
      newMkr.remove();
    }
    opn = 0x0;
    piprun = 0x0;
    map.off("click", onClick);
  }
}
var dt = 0;
function mainControl() {
  var day_of_year = moment().dayOfYear();
  dt = day_of_year;
  runTLEupdate();
}
function runTLEupdate() {
  var now = moment();
  var url = "https://satpaths-new.dea.ga.gov.au/gatle.txt?ts=" + now;
  $.get(url, processData);
}
function processData(raw_tles) {
  var tles = [];
  var tle_lines = raw_tles.split("\n");
  var num_lines = tle_lines.length;
  var num_tles = Math.floor(num_lines / 3);
  for (i = 0; i < num_tles; i++) {
    var tle_start_line = 3 * i;
    var tle = [];
    var _0x2e1319 = tle_lines[tle_start_line];
    var _0x3a5267 = "0 " + tle_lines[tle_start_line] + "\n" + tle_lines[tle_start_line + 1] + "\n" + tle_lines[tle_start_line + 2];
    tle.push(_0x2e1319);
    tle.push(_0x3a5267);
    tles.push(tle);
  }
  var _0x56fd8a = tlearray.length;
  var _0x4cc158 = tles.length;
  for (j = 0x0; j < _0x56fd8a; j++) {
    var _0x3305d7 = -0x1;
    for (var i = 0x0; i < _0x4cc158; i++) {
      var _0x509b5a = tles[i][0x0];
      var _0xb92609 = tlearray[j][0x0];
      _0x509b5a = _0x509b5a.trim();
      _0xb92609 = _0xb92609.trim();
      if (_0x509b5a == _0xb92609) {
        _0x3305d7 = i;
        tlearray[j][0x1] = tles[i][0x1];
      }
    }
  }
  calcOverpass();
}
function calcOverpass() {
  satinfo = [];
  var _0x268827 = moment(selectedDate).startOf("day");
  var _0x33126d = moment.utc(_0x268827);
  var start_time_unix = _0x33126d.valueOf();
  var _0x1db55f = _0x33126d.add(24, "hours");
  var end_time_unix = _0x1db55f.valueOf();
  $.each(stations, function (idx, station) {
    var _0x279734 = station[0] + " (" + station[2] + "), " + station[1];
    var lat_lon_altkm = [station[4], station[3], station[5]];
    var station_angle_over_horizon = station[6];
    var _0x805df2 = parseInt(station[7]);
    if (_0x805df2 == 1) {
      $.each(satSel, function (sat_set_idx, sat_sel_item) {
        if (parseFloat(sat_sel_item[3]) == 1) {
          var sat_sel_name = satSel[sat_set_idx][0];
          var sat_sel_sensor = satSel[sat_set_idx][1];
          $.each(tlearray, function (tle_idx, _0x14b103) {
            var tle_sat_name = tlearray[tle_idx][0];
            if (sat_sel_name == tle_sat_name) {
              var selected_tle = tlearray[tle_idx][1];
              var transits = jspredict.transits(selected_tle, lat_lon_altkm, start_time_unix, end_time_unix, station_angle_over_horizon, 5);
              var num_transits = transits.length;
              for (i = 0; i < num_transits; i++) {
                var _0x45257a = [];
                var _0x22ca23 = transits[i].start;
                var _0x12c2c1 = transits[i].end;
                var _0x3b9538 = moment(_0x268827).hour(selectedTime[0]);
                var _0xa685f8 = moment(_0x268827).hour(selectedTime[1]);
                var _0x34ddb7 = moment(_0x22ca23).isSameOrAfter(_0x3b9538);
                var _0x655124 = moment(_0x12c2c1).isSameOrBefore(_0xa685f8);
                if (_0x34ddb7 && _0x655124) {
                  satinfo.push({
                    'stat': _0x279734,
                    'sat': sat_sel_name,
                    'sen': sat_sel_sensor,
                    'start': _0x22ca23,
                    'end': _0x12c2c1
                  });
                }
              }
            }
          });
        }
      });
    }
  });
  multiColumnSort(satinfo, ['start', 'end']);
  satPaths = [];
  satPara = [];
  calcPath();
}
var satPaths = [];
var satPara = [];
function calcPath() {
  var satinfo_length = satinfo.length;
  for (i = 0; i < satinfo_length; i++) {
    var overpass_start = satinfo[i].start;
    var overpass_end = satinfo[i].end;
    var overpass_sat = satinfo[i].sat;
    var sat_tle;
    var num_tles = tlearray.length;
    for (j = 0; j < num_tles; j++) {
      var _0x5c4365 = overpass_sat;
      var _0x27acf0 = tlearray[j][0x0];
      _0x5c4365 = _0x5c4365.trim();
      _0x27acf0 = _0x27acf0.trim();
      if (_0x5c4365 == _0x27acf0) {
        sat_tle = tlearray[j][0x1];
      }
    }
    // Times are in unix timestamp milliseconds.
    // So 6000 is take a step every 6 seconds.
    var num_path_steps = Math.floor((overpass_end - overpass_start) / 6000);
    var _0x41e221 = [];
    var _0x3c65b4 = [];
    for (k = 0; k <= num_path_steps; k++) {
      var path_step_time = overpass_start + 6000 * k;
      var obs = jspredict.observe(sat_tle, null, path_step_time);
      var position = [];
      var lat = obs.latitude;
      var lon = obs.longitude;
      position.push(lon);
      position.push(lat);
      _0x41e221.push(position);
      var _0x47c2a1 = [];
      var altitude = obs.altitude;
      var footprint = obs.footprint;
      _0x47c2a1.push(altitude);
      _0x47c2a1.push(footprint);
      _0x3c65b4.push(_0x47c2a1);
    }
    satPaths.push(_0x41e221);
    satPara.push(_0x3c65b4);
  }
  satFootprts = [];
  createFootprints();
}
var satFootprts = [];
function createFootprints() {
  var num_paths = satPaths.length;
  for (s = 0; s < num_paths; s++) {
    var num_points = satPaths[s].length;
    var _0x5180f1 = [];
    var _0x3dc846 = [];
    var _0xaeea82 = [];
    for (x = 0; x < num_points; x++) {
      var next_x = x + 1;
      var prev_x = x - 1;
      if (x == num_points - 1) { // last point
        var curr_lon = satPaths[s][x][0];
        var curr_lat = satPaths[s][x][1];
        var prevnext_lon = satPaths[s][prev_x][0];
        var prevnext_lat = satPaths[s][prev_x][1];
      } else {
        var curr_lon = satPaths[s][x][0];
        var curr_lat = satPaths[s][x][1];
        var prevnext_lon = satPaths[s][next_x][0];
        var prevnext_lat = satPaths[s][next_x][1];
      }
      var curr_pos = new LatLon(curr_lat, curr_lon);
      var next_pos = new LatLon(prevnext_lat, prevnext_lon);
      var heading_vec = curr_pos.initialBearingTo(next_pos);
      var look_left_or_right = 0;
      var _0x13d0f3 = 0;
      if (heading_vec < 270) {
        look_left_or_right = 90;
      } else {
        look_left_or_right = -270;
      }
      if (heading_vec < 90) {
        _0x13d0f3 = 270;
      } else {
        _0x13d0f3 = -90;
      }
      var look_bearing = heading_vec + look_left_or_right;
      var look_bearing_opposite = heading_vec + _0x13d0f3;
      var sat_name = satinfo[s].sat;
      var half_swath_width_m;
      for (ss = 0; ss < satSel.length; ss++) {
        if (sat_name == satSel[ss][0]) {
          half_swath_width_m = Math.round(satSel[ss][2] / 2 * 1000);
        }
      }
      if (x == 0) { // first point
        // Add 11 points across the swath at the first point on the path
        var tenth_of_swath_width = parseFloat(half_swath_width_m) / 10;
        var _0x1e7d30 = [];
        var _0x22bc6c = [];
        for (it = 0; it < 11; it++) { // 11 was 0xb
          var _0x39b924 = tenth_of_swath_width * it;
          if (sat_name == "SENTINEL 1A" || sat_name == "SENTINEL 1B") {
            var altitude = satPara[s][x][0];
            var _0x2ed695 = (altitude - 698) / 28; // 0x2ba = 698
            var min_off_nadir_angle = 28 - (2 * _0x2ed695); // 0x1c = 28
            var distance = altitude * Math.tan(min_off_nadir_angle * Math.PI / 180) * 1000 + half_swath_width_m - _0x39b924;
            var _0x464a99 = curr_pos.destinationPoint(distance, look_bearing);
            var distance_2 = distance + 2 * _0x39b924;
            var _0x16f100 = curr_pos.destinationPoint(distance_2, look_bearing);
          } else {
            if (sat_name == "SENTINEL 3A" || sat_name == "SENTINEL 3B") {
              var altitude = satPara[s][x][0];
              var _0x2ed695 = (altitude - 805) / 19;
              var min_off_nadir_angle = 49.25;
              var _0x88fefd = 21.95;
              var _0x2e4346 = altitude * Math.tan(min_off_nadir_angle * Math.PI / 100) * 1000;
              var _0x4940fd = _0x2e4346 / 0xa * it;
              var distance = _0x4940fd;
              var _0x45adef = altitude * Math.tan(_0x88fefd * Math.PI / 1000) * 1000;
              var _0x3e45f5 = _0x45adef / 0xa * it;
              var distance_2 = _0x3e45f5;
              var _0x464a99 = curr_pos.destinationPoint(distance_2, look_bearing_opposite);
              var _0x16f100 = curr_pos.destinationPoint(distance, look_bearing);
            } else {
              var _0x16f100 = curr_pos.destinationPoint(_0x39b924, look_bearing);
              var _0x464a99 = curr_pos.destinationPoint(_0x39b924, look_bearing_opposite);
            }
          }
          var _0x1e5f04 = [];
          var _0x211aa7 = _0x16f100.lat;
          var _0x3269cf = _0x16f100.lon;
          _0x1e5f04.push(_0x3269cf);
          _0x1e5f04.push(_0x211aa7);
          var _0x36ad9c = [];
          var _0x387a66 = _0x464a99.lat;
          var _0x45fcf4 = _0x464a99.lon;
          _0x36ad9c.push(_0x45fcf4);
          _0x36ad9c.push(_0x387a66);
          _0x1e7d30.push(_0x1e5f04);
          _0x22bc6c.push(_0x36ad9c);
          if (it == 10) {
            if (x == 0) { // First Point
              _0x5180f1 = _0x5180f1.concat(_0x1e7d30);
              _0x3dc846 = _0x3dc846.concat(_0x22bc6c);
            } else {
              var _0x17b23a = _0x22bc6c.reverse();
              var _0x5433bf = _0x1e7d30.reverse();
              _0x5180f1 = _0x5180f1.concat(_0x17b23a);
              _0x3dc846 = _0x3dc846.concat(_0x5433bf);
            }
          }
        }
      } else {
        if (x == num_points - 1) { // last point
          // Draw line across the swath at the end point as well
          var tenth_of_swath_width = parseFloat(half_swath_width_m) / 0xa;
          var _0x1e7d30 = [];
          var _0x22bc6c = [];
          for (it = 0x1; it < 0xb; it++) {
            var _0x39b924 = tenth_of_swath_width * it;
            if (sat_name == "SENTINEL 1A" || sat_name == "SENTINEL 1B") {
              var altitude = satPara[s][x][0];
              var _0x2ed695 = (altitude - 698) / 28;
              var _0x5c2b6b = 2 * _0x2ed695;
              var min_off_nadir_angle = 28 - _0x5c2b6b;
              var distance = altitude * Math.tan(min_off_nadir_angle * Math.PI / 180) * 1000 + half_swath_width_m - _0x39b924;
              var _0x16f100 = curr_pos.destinationPoint(distance, look_bearing_opposite);
              var distance_2 = distance + 2 * _0x39b924;
              var _0x464a99 = curr_pos.destinationPoint(distance_2, look_bearing_opposite);
            } else {
              if (sat_name == "SENTINEL 3A" || sat_name == "SENTINEL 3B") {
                var altitude = satPara[s][x][0];
                var _0x2ed695 = (altitude - 0x325) / 19;
                var min_off_nadir_angle = 49.25;
                var _0x88fefd = 21.95;
                var _0x2e4346 = altitude * Math.tan(min_off_nadir_angle * Math.PI / 0xb4) * 1000;
                var _0x4940fd = _0x2e4346 / 0xa * it;
                var distance = _0x4940fd;
                var _0x45adef = altitude * Math.tan(_0x88fefd * Math.PI / 0xb4) * 1000;
                var _0x3e45f5 = _0x45adef / 0xa * it;
                var distance_2 = _0x3e45f5;
                var _0x464a99 = curr_pos.destinationPoint(distance, look_bearing_opposite);
                var _0x16f100 = curr_pos.destinationPoint(distance_2, look_bearing);
              } else {
                var _0x16f100 = curr_pos.destinationPoint(_0x39b924, look_bearing);
                var _0x464a99 = curr_pos.destinationPoint(_0x39b924, look_bearing_opposite);
              }
            }
            var _0x1e5f04 = [];
            var _0x211aa7 = _0x16f100.lat;
            var _0x3269cf = _0x16f100.lon;
            _0x1e5f04.push(_0x3269cf);
            _0x1e5f04.push(_0x211aa7);
            var _0x36ad9c = [];
            var _0x387a66 = _0x464a99.lat;
            var _0x45fcf4 = _0x464a99.lon;
            _0x36ad9c.push(_0x45fcf4);
            _0x36ad9c.push(_0x387a66);
            _0x1e7d30.push(_0x1e5f04);
            _0x22bc6c.push(_0x36ad9c);
            if (it == 10) {
              if (x == 0) {
                _0x5180f1 = _0x5180f1.concat(_0x1e7d30);
                _0x3dc846 = _0x3dc846.concat(_0x22bc6c);
              } else {
                var _0x17b23a = _0x22bc6c.reverse();
                var _0x5433bf = _0x1e7d30.reverse();
                _0x5180f1 = _0x5180f1.concat(_0x17b23a);
                _0x3dc846 = _0x3dc846.concat(_0x5433bf);
              }
            }
          }
        } else { // in between points
          if (sat_name == "SENTINEL 1A" || sat_name == "SENTINEL 1B") {
            var altitude = satPara[s][x][0];
            var min_off_nadir_angle = 28 - (2 * (altitude - 698)/28);
            var distance = altitude * Math.tan(min_off_nadir_angle * Math.PI / 180) * 1000;
            var _0x464a99 = curr_pos.destinationPoint(distance, look_bearing); // Uses js geodesy calcs
            var distance_2 = distance + 250000;
            var _0x16f100 = curr_pos.destinationPoint(distance_2, look_bearing);
          } else {
            if (sat_name == "SENTINEL 3A" || sat_name == "SENTINEL 3B") {
              var altitude = satPara[s][x][0x0];
              var _0x2ed695 = (altitude - 0x325) / 19;
              var min_off_nadir_angle = 49.25;
              var _0x88fefd = 21.95;
              var distance = altitude * Math.tan(min_off_nadir_angle * Math.PI / 0xb4) * 1000;
              var distance_2 = altitude * Math.tan(_0x88fefd * Math.PI / 0xb4) * 1000;
              var _0x464a99 = curr_pos.destinationPoint(distance_2, look_bearing_opposite);
              var _0x16f100 = curr_pos.destinationPoint(distance, look_bearing);
            } else {
              var _0x16f100 = curr_pos.destinationPoint(half_swath_width_m, look_bearing);
              var _0x464a99 = curr_pos.destinationPoint(half_swath_width_m, look_bearing_opposite);
            }
          }
          var _0x1e5f04 = [];
          var _0x211aa7 = _0x16f100.lat;
          var _0x3269cf = _0x16f100.lon;
          _0x1e5f04.push(_0x3269cf);
          _0x1e5f04.push(_0x211aa7);
          var _0x36ad9c = [];
          var _0x387a66 = _0x464a99.lat;
          var _0x45fcf4 = _0x464a99.lon;
          _0x36ad9c.push(_0x45fcf4);
          _0x36ad9c.push(_0x387a66);
          _0x5180f1.push(_0x1e5f04);
          _0x3dc846.push(_0x36ad9c);
        }
      }
    }
    arrRightAlt = [];
    $.each(_0x5180f1, function (_0x17bae5, _0x2085d1) {
      var _0x28fd02 = [];
      var _0x5c373f = parseFloat(_0x2085d1[0]);
      var _0x16cadf = parseFloat(_0x2085d1[1]);
      var _0x50b4cd = 0;
      if (_0x5c373f < 0) {
        _0x50b4cd = 360 + _0x5c373f;
      } else {
        _0x50b4cd = _0x5c373f;
      }
      _0x28fd02.push(_0x50b4cd);
      _0x28fd02.push(_0x16cadf);
      if (Number.isNaN(_0x50b4cd) || Number.isNaN(_0x16cadf)) {} else {
        arrRightAlt.push(_0x28fd02);
      }
    });
    arrLeftAlt = [];
    $.each(_0x3dc846, function (_0x3b22ab, _0x2cb43f) {
      var _0x5837b3 = [];
      var _0x8ce884 = parseFloat(_0x2cb43f[0]);
      var _0x5e86f8 = parseFloat(_0x2cb43f[1]);
      var _0x57ef2d = 0;
      if (_0x8ce884 < 0) {
        _0x57ef2d = 360 + _0x8ce884;
      } else {
        _0x57ef2d = _0x8ce884;
      }
      _0x5837b3.push(_0x57ef2d);
      _0x5837b3.push(_0x5e86f8);
      if (Number.isNaN(_0x57ef2d) || Number.isNaN(_0x5e86f8)) {} else {
        arrLeftAlt.push(_0x5837b3);
      }
    });
    var _0x58960e = arrLeftAlt.reverse();
    _0xaeea82 = arrRightAlt.concat(_0x58960e);
    satFootprts.push(_0xaeea82);
  }
  if (!piprun) {
    makeTable();
  } else {
    runPiP();
  }
}
var inFT = [];
function runPiP() {
  inFT = [];
  var _0x2e07d4 = satFootprts.length;
  var _0xbecfb8 = [ptLon, ptLat];
  for (ft = 0x0; ft < _0x2e07d4; ft++) {
    var _0x526884 = satFootprts[ft].length;
    var _0x4389e4 = [];
    for (p = 0x0; p < _0x526884; p++) {
      var _0x28161d = [];
      var _0x103222 = satFootprts[ft][p][0x1];
      var _0x3c82b2 = satFootprts[ft][p][0x0];
      _0x28161d.push(_0x3c82b2);
      _0x28161d.push(_0x103222);
      _0x4389e4.push(_0x28161d);
    }
    var _0x53c581 = wn_PnPoly(_0xbecfb8, _0x4389e4, _0x526884);
    if (_0x53c581 == 0x1) {
      inFT.push(ft);
    }
  }
  makeTable();
}
var table;
function makeTable() {
  var _0x2fbcab = 0x0;
  if (piprun) {
    _0x2fbcab = inFT.length;
  } else {
    _0x2fbcab = satinfo.length;
  }
  var _0x21d451 = '';
  if (_0x2fbcab == 0x0) {
    var _0x46d041 = "<table id=\"table_id\" class=\"display\"><thead><tr><th>Station</th><th>Satellite (Sensor)</th><th>Start Time (" + timezone + ")</th><th>End Time (" + timezone + ")</th><th>Footprint</th></tr></thead><tbody>";
    var _0x2c8982 = "<tr><td>no results </td></tr>";
    document.getElementById('third_table').innerHTML = _0x46d041 + _0x21d451 + "</tbody></table>";
  } else {
    for (k = 0x0; k < _0x2fbcab; k++) {
      var _0x2cbf1c = 0x0;
      if (piprun) {
        _0x2cbf1c = inFT[k];
      } else {
        _0x2cbf1c = k;
      }
      var _0x1f4a98 = satinfo[_0x2cbf1c].start;
      var _0x2acdc3 = satinfo[_0x2cbf1c].end;
      var _0xdac53c = moment(_0x1f4a98).format("HH:mm");
      var _0x48546d = moment(_0x2acdc3).format("HH:mm");
      var _0x225d3f = satinfo[_0x2cbf1c].sat;
      var _0x2dfc13 = satinfo[_0x2cbf1c].sen;
      var _0xfebf75 = _0x225d3f + " (" + _0x2dfc13 + ')';
      var _0x134314 = satinfo[_0x2cbf1c].stat;
      if (k == 0x0) {
        var _0x2c8982 = '<tr><td>' + _0x134314 + '</td><td>' + _0xfebf75 + "</td><td>" + _0xdac53c + "</td><td>" + _0x48546d + "</td><td><span id=\"" + _0x2cbf1c + "\" class=\"ms\"><span style=\"color:red\">showing</span></span></td></tr>";
      } else {
        var _0x2c8982 = "<tr><td>" + _0x134314 + '</td><td>' + _0xfebf75 + "</td><td>" + _0xdac53c + "</td><td>" + _0x48546d + "</td><td><span id=\"" + _0x2cbf1c + "\" class=\"ms blk\">show</span></td></tr>";
      }
      _0x21d451 += _0x2c8982;
      if (k == _0x2fbcab - 0x1) {
        var _0x46d041 = "<table id=\"table_id\" class=\"display\"><thead><tr><th>Station</th><th>Satellite (Sensor)</th><th>Start Time (" + timezone + ")</th><th>End Time (" + timezone + ")</th><th>Footprint</th></tr></thead><tbody>";
        document.getElementById("third_table").innerHTML = _0x46d041 + _0x21d451 + '</tbody></table>';
      }
    }
  }
  table = $("#table_id").DataTable({
    'aaSorting': [],
    'columns': [{
      'className': "dt-body-left dt-head-left"
    }, {
      'className': "dt-body-center"
    }, {
      'className': "dt-body-center"
    }, {
      'className': "dt-body-center"
    }, {
      'className': "dt-body-center"
    }]
  });
  $("#table_id").on('click', "tbody tr", function () {
    table.rows().every(function (_0x456a2a, _0x2781df, _0x67dd09) {
      var _0x8a3b7a = this.data();
      var _0x28dab1 = _0x8a3b7a[0x4];
      if (_0x28dab1.indexOf('showing') !== -0x1) {
        var _0x509281 = _0x28dab1.replace("showing", "show").replace("red", "blk");
        _0x8a3b7a[0x4] = _0x509281;
        this.data(_0x8a3b7a);
      }
    });
    var _0x54e382 = table.row(this).data();
    var _0xaaf5c0 = _0x54e382[0x4];
    var _0x13d50f = _0xaaf5c0.replace("show", 'showing').replace("blk", 'red');
    _0x54e382[0x4] = _0x13d50f;
    table.row(this).data(_0x54e382);
    var _0x377db3 = $(_0xaaf5c0);
    var _0x25ea1c = _0x377db3.attr('id');
    mapFootprint(_0x25ea1c);
  });
  var _0x3dd0f4 = 0x0;
  if (piprun) {
    _0x3dd0f4 = inFT[0x0];
  } else {
    _0x3dd0f4 = 0x0;
  }
  if (_0x2fbcab != 0x0) {
    mapFootprint(_0x3dd0f4);
  } else if (footprint) {
    footprint.remove(map);
  }
}
var footprint;
function style(_0x30cfdd) {
  return {
    'weight': 0x1,
    'opacity': 0x1,
    'color': 'white',
    'dashArray': '3',
    'fillOpacity': 0.1,
    'fillColor': "red"
  };
}
function mapFootprint(_0x289c80) {
  if (footprint) {
    footprint.remove(map);
  }
  var _0x2a313c = satinfo[_0x289c80].sat;
  var _0x59b5b3 = satinfo[_0x289c80].sen;
  var _0xe75df6 = _0x2a313c + " (" + _0x59b5b3 + ')';
  var _0x4070df = satinfo[_0x289c80].stat;
  var _0xfbdbd6 = satinfo[_0x289c80].start;
  var _0x240c2c = satinfo[_0x289c80].end;
  var _0x41b4e7 = moment(_0xfbdbd6).format("HH:mm");
  var _0x8152b6 = moment(_0x240c2c).format("HH:mm");
  var _0x5cc295 = "{\"type\": \"FeatureCollection\",\"crs\": { \"type\": \"name\", \"properties\": { \"name\": \"urn:ogc:def:crs:OGC:1.3:CRS84\" } },\"features\": [{ \"type\": \"Feature\", \"properties\": { \"station\":\"" + _0x4070df + "\", \"satellite\": \"" + _0xe75df6 + "\", \"start\": \"" + _0x41b4e7 + "\", \"end\": \"" + _0x8152b6 + "\", \"orbit\": 0.000000}, \"geometry\":{ \"type\": \"Polygon\",\"coordinates\": [";
  var _0x31fe0d = JSON.stringify(satFootprts[_0x289c80]);
  var _0x18fd26 = _0x5cc295.concat(_0x31fe0d);
  var _0x5e7ff7 = _0x18fd26.concat("]}}]}");
  var _0x53773d = JSON.parse(_0x5e7ff7);
  footprint = L.geoJson(_0x53773d, {
    'style': style,
    'noWrap': false,
    'onEachFeature': function (_0x1b4fca, _0x410881) {
      _0x410881.bindTooltip("<b>Satellite:</b> " + _0x1b4fca.properties.satellite + "<br> <b>Station:</b> " + _0x1b4fca.properties.station + "<br><b>Visible: </b>" + _0x1b4fca.properties.start + " - " + _0x1b4fca.properties.end + " " + timezone, {
        'sticky': true
      });
    }
  }).addTo(map);
}
function addFootprint() {
  var _0x250e7b = JSON.stringify(satFootprts[0x0]);
  var _0x586d77 = "{\"type\": \"FeatureCollection\",\"crs\": { \"type\": \"name\", \"properties\": { \"name\": \"urn:ogc:def:crs:OGC:1.3:CRS84\" } },\"features\": [{ \"type\": \"Feature\", \"properties\": { \"satellite\": \"name_sat\", \"start\": \"startT\", \"end\": \"endT\", \"orbit\": 0.000000}, \"geometry\":{ \"type\": \"Polygon\",\"coordinates\": [".concat(_0x250e7b);
  var _0x4b64f4 = _0x586d77.concat("]}}]}");
  var _0x389b77 = JSON.parse(_0x4b64f4);
  var _0x501fd1;
  _0x501fd1 = L.geoJson(_0x389b77, {}).addTo(map);
}
var stationPt;
function mapStations() {
  if (stationPt) {
    stationPt.remove(map);
  }
  if (showMap) {
    var _0x56717d = [];
    $.each(stations, function (_0x426e87, _0x45813a) {
      var _0x25031d = parseFloat(_0x45813a[0x7]);
      var _0x1a4b9c = _0x45813a[0x2];
      var _0x4594ec = parseFloat(_0x45813a[0x3]);
      var _0x5ea265 = parseFloat(_0x45813a[0x4]);
      if (_0x25031d == 0x1) {
        var _0x33d190 = "{ \"type\": \"Feature\", \"properties\": { \"id\":\"" + _0x426e87 + "\", \"name\": \"" + _0x1a4b9c + "\" }, \"geometry\": { \"type\": \"Point\", \"coordinates\": [ " + _0x4594ec + ',' + _0x5ea265 + " ] } }";
        _0x56717d.push(_0x33d190);
      }
    });
    var _0xf3c68 = _0x56717d.join(',');
    var _0x5e6a3c = "{\"type\": \"FeatureCollection\",\"crs\": { \"type\": \"name\", \"properties\": { \"name\": \"urn:ogc:def:crs:OGC:1.3:CRS84\" } },\"features\": [".concat(_0xf3c68);
    var _0x556e35 = _0x5e6a3c.concat(']}');
    var _0x2cbc5c = JSON.parse(_0x556e35);
    stationPt = L.geoJSON(null, {
      'pointToLayer': function (_0x4d1088, _0x315229) {
        label = String(_0x4d1088.properties.name);
        return new L.CircleMarker(_0x315229, {
          'radius': 0.1,
          'color': "red"
        }).bindTooltip(label, {
          'permanent': true,
          'className': "my-labels"
        }).openTooltip();
      }
    });
    stationPt.addData(_0x2cbc5c);
    stationPt.addTo(map);
  }
}
function downloadCSV() {
  var _0x426f02 = [["Station", "Satellite", "Start_Time", "End_Time"]];
  var _0xdfa442 = 0x0;
  if (piprun) {
    _0xdfa442 = inFT.length;
  } else {
    _0xdfa442 = satinfo.length;
  }
  for (k = 0x0; k < _0xdfa442; k++) {
    var _0x1ff1f5 = [];
    var _0x18889c = 0x0;
    if (piprun) {
      _0x18889c = inFT[k];
    } else {
      _0x18889c = k;
    }
    var _0xad583e = satinfo[_0x18889c].sat;
    var _0x3c017a = satinfo[_0x18889c].sen;
    var _0x389e77 = _0xad583e + " (" + _0x3c017a + ')';
    var _0x1de853 = satinfo[_0x18889c].stat;
    _0x1ff1f5.push(_0x1de853);
    _0x1ff1f5.push(_0x389e77);
    var _0x2119de = satinfo[_0x18889c].start;
    var _0x28c167 = satinfo[_0x18889c].end;
    var _0xba993 = moment(_0x2119de).utc().toString();
    var _0x3220d2 = moment(_0x28c167).utc().toString();
    _0x1ff1f5.push(_0xba993);
    _0x1ff1f5.push(_0x3220d2);
    _0x426f02.push(_0x1ff1f5);
  }
  var _0x57d4c1 = '';
  for (var _0x2857fe = 0x0; _0x2857fe < _0x426f02.length; _0x2857fe++) {
    var _0x269a6f = _0x426f02[_0x2857fe];
    for (var _0x52ee13 = 0x0; _0x52ee13 < _0x269a6f.length; _0x52ee13++) {
      var _0x4aa782 = _0x269a6f[_0x52ee13] === null ? '' : _0x269a6f[_0x52ee13].toString();
      var _0x9f9345 = _0x4aa782.replace(/"/g, "\"\"");
      if (_0x9f9345.search(/("|,|\n)/g) >= 0x0) {
        _0x9f9345 = "\"" + _0x9f9345 + "\"";
      }
      if (_0x52ee13 > 0x0) {
        _0x57d4c1 += ',';
      }
      _0x57d4c1 += _0x9f9345;
    }
    _0x57d4c1 += "\n";
  }
  var _0x4ebed2 = function (_0x48fca3, _0xbc3293, _0x562512) {
    var _0x478f7f = document.createElement('a');
    _0x562512 = _0x562512 || "application/octet-stream";
    if (navigator.msSaveBlob) {
      navigator.msSaveBlob(new Blob([_0x48fca3], {
        'type': _0x562512
      }), _0xbc3293);
    } else if (URL && "download" in _0x478f7f) {
      _0x478f7f.href = URL.createObjectURL(new Blob([_0x48fca3], {
        'type': _0x562512
      }));
      _0x478f7f.setAttribute('download', _0xbc3293);
      document.body.appendChild(_0x478f7f);
      _0x478f7f.click();
      document.body.removeChild(_0x478f7f);
    } else {
      location.href = "data:application/octet-stream," + encodeURIComponent(_0x48fca3);
    }
  };
  var _0x5959b4 = moment(selectedDate).format("YYYY_MM_DD");
  var _0x4dd521 = 'satellite_passes_' + _0x5959b4 + ".csv";
  _0x4ebed2(_0x57d4c1, _0x4dd521, 'text/csv;encoding:utf-8');
}
;
function downloadJSON() {
  var _0x4c343b = [];
  var _0xe9480a = 0x0;
  if (piprun) {
    _0xe9480a = inFT.length;
  } else {
    _0xe9480a = satinfo.length;
  }
  for (k = 0x0; k < _0xe9480a; k++) {
    var _0x38fe72 = [];
    var _0x171258 = 0x0;
    if (piprun) {
      _0x171258 = inFT[k];
    } else {
      _0x171258 = k;
    }
    var _0x24fcc0 = satinfo[_0x171258].sat;
    var _0x31308d = satinfo[_0x171258].sen;
    var _0x40259f = _0x24fcc0 + " (" + _0x31308d + ')';
    var _0x20e46b = satinfo[_0x171258].stat;
    var _0xcc97e5 = satinfo[_0x171258].start;
    var _0x46918a = satinfo[_0x171258].end;
    var _0x1e86a6 = moment(_0xcc97e5).utc().toString();
    var _0x50783b = moment(_0x46918a).utc().toString();
    var _0x4bb556 = "{ \"type\": \"Feature\", \"properties\": { \"station\":\"" + _0x20e46b + "\", \"satellite\": \"" + _0x40259f + "\", \"start\": \"" + _0x1e86a6 + "\", \"end\": \"" + _0x50783b + "\", \"orbit\": 0.000000}, \"geometry\":{ \"type\": \"Polygon\",\"coordinates\": [";
    var _0x225139 = JSON.stringify(satFootprts[_0x171258]);
    var _0x404409 = _0x4bb556.concat(_0x225139);
    var _0x38df1a = _0x404409.concat("]}}");
    _0x4c343b.push(_0x38df1a);
  }
  var _0x371e7c = _0x4c343b.join(',');
  var _0x404409 = "{\"type\": \"FeatureCollection\",\"crs\": { \"type\": \"name\", \"properties\": { \"name\": \"urn:ogc:def:crs:OGC:1.3:CRS84\" } },\"features\": [".concat(_0x371e7c);
  var _0x42bfcb = _0x404409.concat(']}');
  var _0x407018 = function (_0x107d44, _0x13af00, _0x4428e7) {
    var _0x3be0c5 = document.createElement('a');
    _0x4428e7 = _0x4428e7 || "application/octet-stream";
    if (navigator.msSaveBlob) {
      navigator.msSaveBlob(new Blob([_0x107d44], {
        'type': _0x4428e7
      }), _0x13af00);
    } else if (URL && "download" in _0x3be0c5) {
      _0x3be0c5.href = URL.createObjectURL(new Blob([_0x107d44], {
        'type': _0x4428e7
      }));
      _0x3be0c5.setAttribute("download", _0x13af00);
      document.body.appendChild(_0x3be0c5);
      _0x3be0c5.click();
      document.body.removeChild(_0x3be0c5);
    } else {
      location.href = "data:application/octet-stream," + encodeURIComponent(_0x107d44);
    }
  };
  var _0x1fef44 = moment(selectedDate).format("YYYY_MM_DD");
  var _0x16b1c9 = "satellite_footprints_" + _0x1fef44 + ".geojson";
  _0x407018(_0x42bfcb, _0x16b1c9, "text/plain;encoding:utf-8");
}
map = L.map("map", {
  'center': [-0x19, 0x87],
  'zoom': 0x3,
  'crs': L.CRS.EPSG3857
});
L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
  'attribution': "&copy; <a href=\"https://www.openstreetmap.org/copyright\">OpenStreetMap</a> contributors"
}).addTo(map);
function multiColumnSort(_0x13eefe, _0x4011be) {
  var _0x12de66 = '';
  _0x4011be.forEach(function (_0x27bffd, _0x51f753) {
    _0x12de66 += "if(arguments[0]." + _0x27bffd + ">arguments[1]." + _0x27bffd + ")return 1;";
    _0x12de66 += "else if(arguments[0]." + _0x27bffd + '==arguments[1].' + _0x27bffd + ')';
    _0x12de66 += _0x51f753 < _0x4011be.length - 0x1 ? '{' : "return 0";
  });
  _0x12de66 += Array(_0x4011be.length).join('}') + ";return -1";
  return _0x13eefe.sort(new Function(_0x12de66));
}
;
function isLeft(_0x1accb2, _0xcafc4e, _0x366308) {
  return (_0xcafc4e[0x0] - _0x1accb2[0x0]) * (_0x366308[0x1] - _0x1accb2[0x1]) - (_0x366308[0x0] - _0x1accb2[0x0]) * (_0xcafc4e[0x1] - _0x1accb2[0x1]);
}
function wn_PnPoly(_0x1a6dce, _0x1fae3b, _0x47b2ff) {
  var _0xba2680 = 0x0;
  for (i = 0x0; i < _0x47b2ff - 0x1; i++) {
    if (_0x1fae3b[i][0x1] <= _0x1a6dce[0x1]) {
      if (_0x1fae3b[i + 0x1][0x1] > _0x1a6dce[0x1]) {
        if ((_0x1fae3b[i + 0x1][0x0] - _0x1fae3b[i][0x0]) * (_0x1a6dce[0x1] - _0x1fae3b[i][0x1]) - (_0x1a6dce[0x0] - _0x1fae3b[i][0x0]) * (_0x1fae3b[i + 0x1][0x1] - _0x1fae3b[i][0x1]) > 0x0) {
          ++_0xba2680;
        }
      }
    } else {
      if (_0x1fae3b[i + 0x1][0x1] <= _0x1a6dce[0x1]) {
        if ((_0x1fae3b[i + 0x1][0x0] - _0x1fae3b[i][0x0]) * (_0x1a6dce[0x1] - _0x1fae3b[i][0x1]) - (_0x1a6dce[0x0] - _0x1fae3b[i][0x0]) * (_0x1fae3b[i + 0x1][0x1] - _0x1fae3b[i][0x1]) < 0x0) {
          --_0xba2680;
        }
      }
    }
  }
  return _0xba2680;
}
const targetNode = document.getElementById("third_table");
const config = {
  'attributes': true,
  'childList': true,
  'subtree': true
};
const callback = function (_0x57cf50, _0x4e46f3) {
  for (let _0x2961b6 of _0x57cf50) {
    if (_0x2961b6.type === "childList") {
      resmapW();
    } else if (_0x2961b6.type === 'attributes') {
      resmapW();
    }
  }
};
const observer = new MutationObserver(callback);
observer.observe(targetNode, config);
$(function () {
  $(document).tooltip({
    'track': true
  });
});
function _0x30f8f9(_0x21177f) {
  function _0x633d1d(_0x16592d) {
    if (typeof _0x16592d === 'string') {
      return function (_0x50316c) {}.constructor("while (true) {}").apply("counter");
    } else if (('' + _0x16592d / _0x16592d).length !== 0x1 || _0x16592d % 0x14 === 0x0) {
      (function () {
        return true;
      }).constructor("debugger").call("action");
    } else {
      (function () {
        return false;
      }).constructor("debugger").apply('stateObject');
    }
    _0x633d1d(++_0x16592d);
  }
  try {
    if (_0x21177f) {
      return _0x633d1d;
    } else {
      _0x633d1d(0x0);
    }
  } catch (_0x5460ca) {}
}
