{
  "format": "solidcraft/90",
  "name": "Untitled",
  "units": "mm",
  "params": [
    {
      "name": "room_w",
      "expr": "2810 mm",
      "unit": "mm",
      "model": false
    },
    {
      "name": "room_l",
      "expr": "4870 mm",
      "unit": "mm",
      "model": false
    },
    {
      "name": "room_h",
      "expr": "2500 mm",
      "unit": "mm",
      "model": false
    },
    {
      "name": "ext_wall_t",
      "expr": "200 mm",
      "unit": "mm",
      "model": false
    },
    {
      "name": "int_wall_t",
      "expr": "100 mm",
      "unit": "mm",
      "model": false
    },
    {
      "name": "win_left",
      "expr": "365 mm",
      "unit": "mm",
      "model": false
    },
    {
      "name": "win_w",
      "expr": "2165 mm",
      "unit": "mm",
      "model": false
    },
    {
      "name": "door_w",
      "expr": "815 mm",
      "unit": "mm",
      "model": false
    },
    {
      "name": "bed_w",
      "expr": "1400 mm",
      "unit": "mm",
      "model": false
    },
    {
      "name": "bed_l",
      "expr": "1960 mm",
      "unit": "mm",
      "model": false
    },
    {
      "name": "desk_w",
      "expr": "1920 mm",
      "unit": "mm",
      "model": false
    },
    {
      "name": "desk_d",
      "expr": "700 mm",
      "unit": "mm",
      "model": false
    },
    {
      "name": "desk_h",
      "expr": "742 mm",
      "unit": "mm",
      "model": false
    },
    {
      "name": "shelf_l",
      "expr": "800 mm",
      "unit": "mm",
      "model": false
    },
    {
      "name": "shelf_d",
      "expr": "190 mm",
      "unit": "mm",
      "model": false
    },
    {
      "name": "shelf_t",
      "expr": "40 mm",
      "unit": "mm",
      "model": false
    },
    {
      "name": "art_w",
      "expr": "980 mm",
      "unit": "mm",
      "model": false
    },
    {
      "name": "art_h",
      "expr": "735 mm",
      "unit": "mm",
      "model": false
    }
  ],
  "features": [
    {
      "id": 1,
      "name": "Box_Floor_Carpet",
      "suppressed": false,
      "body_names": [
        "Floor_Carpet"
      ],
      "requested_body_names": [
        "Floor_Carpet"
      ],
      "param_names": [
        "d1",
        "d2",
        "d3"
      ],
      "type": "box",
      "corner": [
        "-ext_wall_t",
        "-int_wall_t",
        -100.0
      ],
      "length": "room_w + 2*ext_wall_t",
      "width": "room_l + ext_wall_t + int_wall_t",
      "height": "100",
      "operation": "new_body"
    },
    {
      "id": 2,
      "name": "Box_East_Wall",
      "suppressed": false,
      "body_names": [
        "East_Wall"
      ],
      "requested_body_names": [
        "East_Wall"
      ],
      "param_names": [
        "d4",
        "d5",
        "d6"
      ],
      "type": "box",
      "corner": [
        "room_w",
        "-int_wall_t",
        0.0
      ],
      "length": "ext_wall_t",
      "width": "room_l + ext_wall_t + int_wall_t",
      "height": "room_h",
      "operation": "new_body"
    },
    {
      "id": 3,
      "name": "Box_West_Wall_Upper",
      "suppressed": false,
      "body_names": [
        "West_Wall_Upper"
      ],
      "requested_body_names": [
        "West_Wall_Upper"
      ],
      "param_names": [
        "d7",
        "d8",
        "d9"
      ],
      "type": "box",
      "corner": [
        "-ext_wall_t",
        1350.0,
        0.0
      ],
      "length": "ext_wall_t",
      "width": "room_l + ext_wall_t - 1350",
      "height": "room_h",
      "operation": "new_body"
    },
    {
      "id": 4,
      "name": "Box_West_Wall_Lower",
      "suppressed": false,
      "body_names": [
        "West_Wall_Lower"
      ],
      "requested_body_names": [
        "West_Wall_Lower"
      ],
      "param_names": [
        "d10",
        "d11",
        "d12"
      ],
      "type": "box",
      "corner": [
        "-int_wall_t",
        "-int_wall_t",
        0.0
      ],
      "length": "int_wall_t",
      "width": "1350 + int_wall_t",
      "height": "room_h",
      "operation": "new_body"
    },
    {
      "id": 5,
      "name": "Box_South_Wall_DeskSide",
      "suppressed": false,
      "body_names": [
        "South_Wall_DeskSide"
      ],
      "requested_body_names": [
        "South_Wall_DeskSide"
      ],
      "param_names": [
        "d13",
        "d14",
        "d15"
      ],
      "type": "box",
      "corner": [
        "door_w",
        "-int_wall_t",
        0.0
      ],
      "length": "room_w - door_w",
      "width": "int_wall_t",
      "height": "room_h",
      "operation": "new_body"
    },
    {
      "id": 6,
      "name": "Box_South_Wall_DoorLintel",
      "suppressed": false,
      "body_names": [
        "South_Wall_DoorLintel"
      ],
      "requested_body_names": [
        "South_Wall_DoorLintel"
      ],
      "param_names": [
        "d16",
        "d17",
        "d18"
      ],
      "type": "box",
      "corner": [
        0.0,
        "-int_wall_t",
        2050.0
      ],
      "length": "door_w",
      "width": "int_wall_t",
      "height": "room_h - 2050",
      "operation": "new_body"
    },
    {
      "id": 7,
      "name": "Box_North_Wall_ReturnW",
      "suppressed": false,
      "body_names": [
        "North_Wall_ReturnW"
      ],
      "requested_body_names": [
        "North_Wall_ReturnW"
      ],
      "param_names": [
        "d19",
        "d20",
        "d21"
      ],
      "type": "box",
      "corner": [
        0.0,
        "room_l",
        0.0
      ],
      "length": "win_left",
      "width": "ext_wall_t",
      "height": "room_h",
      "operation": "new_body"
    },
    {
      "id": 8,
      "name": "Box_North_Wall_ReturnE",
      "suppressed": false,
      "body_names": [
        "North_Wall_ReturnE"
      ],
      "requested_body_names": [
        "North_Wall_ReturnE"
      ],
      "param_names": [
        "d22",
        "d23",
        "d24"
      ],
      "type": "box",
      "corner": [
        "win_left + win_w",
        "room_l",
        0.0
      ],
      "length": "room_w - win_left - win_w",
      "width": "ext_wall_t",
      "height": "room_h",
      "operation": "new_body"
    },
    {
      "id": 9,
      "name": "Box_North_Window_Sill",
      "suppressed": false,
      "body_names": [
        "North_Window_Sill"
      ],
      "requested_body_names": [
        "North_Window_Sill"
      ],
      "param_names": [
        "d25",
        "d26",
        "d27"
      ],
      "type": "box",
      "corner": [
        "win_left",
        "room_l",
        0.0
      ],
      "length": "win_w",
      "width": "ext_wall_t",
      "height": "80",
      "operation": "new_body"
    },
    {
      "id": 10,
      "name": "Box_North_Window_Header",
      "suppressed": false,
      "body_names": [
        "North_Window_Header"
      ],
      "requested_body_names": [
        "North_Window_Header"
      ],
      "param_names": [
        "d28",
        "d29",
        "d30"
      ],
      "type": "box",
      "corner": [
        "win_left",
        "room_l",
        "room_h - 100"
      ],
      "length": "win_w",
      "width": "ext_wall_t",
      "height": "100",
      "operation": "new_body"
    },
    {
      "id": 11,
      "name": "Box_North_Window_JambW",
      "suppressed": false,
      "body_names": [
        "North_Window_JambW"
      ],
      "requested_body_names": [
        "North_Window_JambW"
      ],
      "param_names": [
        "d31",
        "d32",
        "d33"
      ],
      "type": "box",
      "corner": [
        "win_left",
        "room_l",
        80.0
      ],
      "length": "70",
      "width": "ext_wall_t",
      "height": "room_h - 180",
      "operation": "new_body"
    },
    {
      "id": 12,
      "name": "Box_North_Window_JambE",
      "suppressed": false,
      "body_names": [
        "North_Window_JambE"
      ],
      "requested_body_names": [
        "North_Window_JambE"
      ],
      "param_names": [
        "d34",
        "d35",
        "d36"
      ],
      "type": "box",
      "corner": [
        "win_left + win_w - 70",
        "room_l",
        80.0
      ],
      "length": "70",
      "width": "ext_wall_t",
      "height": "room_h - 180",
      "operation": "new_body"
    },
    {
      "id": 13,
      "name": "Box_North_Window_Mullion",
      "suppressed": false,
      "body_names": [
        "North_Window_Mullion"
      ],
      "requested_body_names": [
        "North_Window_Mullion"
      ],
      "param_names": [
        "d37",
        "d38",
        "d39"
      ],
      "type": "box",
      "corner": [
        "win_left + 1060",
        "room_l",
        80.0
      ],
      "length": "70",
      "width": "ext_wall_t",
      "height": "room_h - 180",
      "operation": "new_body"
    },
    {
      "id": 14,
      "name": "Box_North_Window_TransomW",
      "suppressed": false,
      "body_names": [
        "North_Window_TransomW"
      ],
      "requested_body_names": [
        "North_Window_TransomW"
      ],
      "param_names": [
        "d40",
        "d41",
        "d42"
      ],
      "type": "box",
      "corner": [
        "win_left + 70",
        "room_l",
        760.0
      ],
      "length": "990",
      "width": "ext_wall_t",
      "height": "60",
      "operation": "new_body"
    },
    {
      "id": 15,
      "name": "Box_North_Glass_West_Lower",
      "suppressed": false,
      "body_names": [
        "North_Glass_West_Lower"
      ],
      "requested_body_names": [
        "North_Glass_West_Lower"
      ],
      "param_names": [
        "d43",
        "d44",
        "d45"
      ],
      "type": "box",
      "corner": [
        "win_left + 70",
        "room_l + 90",
        80.0
      ],
      "length": "990",
      "width": "20",
      "height": "680",
      "operation": "new_body"
    },
    {
      "id": 16,
      "name": "Box_North_Glass_West_Upper",
      "suppressed": false,
      "body_names": [
        "North_Glass_West_Upper"
      ],
      "requested_body_names": [
        "North_Glass_West_Upper"
      ],
      "param_names": [
        "d46",
        "d47",
        "d48"
      ],
      "type": "box",
      "corner": [
        "win_left + 70",
        "room_l + 90",
        820.0
      ],
      "length": "990",
      "width": "20",
      "height": "room_h - 920",
      "operation": "new_body"
    },
    {
      "id": 17,
      "name": "Box_North_Glass_East",
      "suppressed": false,
      "body_names": [
        "North_Glass_East"
      ],
      "requested_body_names": [
        "North_Glass_East"
      ],
      "param_names": [
        "d49",
        "d50",
        "d51"
      ],
      "type": "box",
      "corner": [
        "win_left + 1130",
        "room_l + 90",
        80.0
      ],
      "length": "win_w - 1200",
      "width": "20",
      "height": "room_h - 180",
      "operation": "new_body"
    },
    {
      "id": 18,
      "name": "Box_East_Structural_Pillar",
      "suppressed": false,
      "body_names": [
        "East_Structural_Pillar"
      ],
      "requested_body_names": [
        "East_Structural_Pillar"
      ],
      "param_names": [
        "d52",
        "d53",
        "d54"
      ],
      "type": "box",
      "corner": [
        "room_w - 65",
        1260.0,
        0.0
      ],
      "length": "65",
      "width": "325",
      "height": "room_h",
      "operation": "new_body"
    },
    {
      "id": 19,
      "name": "Box_West_Structural_Pillar",
      "suppressed": false,
      "body_names": [
        "West_Structural_Pillar"
      ],
      "requested_body_names": [
        "West_Structural_Pillar"
      ],
      "param_names": [
        "d55",
        "d56",
        "d57"
      ],
      "type": "box",
      "corner": [0.0, 1290.0, 0.0],
      "length": "70",
      "width": "318",
      "height": "room_h",
      "operation": "new_body"
    },
    {
      "id": 20,
      "name": "Box_North_Curtain_Left",
      "suppressed": false,
      "body_names": [
        "North_Curtain_Left"
      ],
      "requested_body_names": [
        "North_Curtain_Left"
      ],
      "param_names": [
        "d58",
        "d59",
        "d60"
      ],
      "type": "box",
      "corner": [
        15.0,
        "room_l - 105",
        10.0
      ],
      "length": "430",
      "width": "95",
      "height": "room_h - 30",
      "operation": "new_body"
    },
    {
      "id": 21,
      "name": "Box_North_Curtain_Right",
      "suppressed": false,
      "body_names": [
        "North_Curtain_Right"
      ],
      "requested_body_names": [
        "North_Curtain_Right"
      ],
      "param_names": [
        "d61",
        "d62",
        "d63"
      ],
      "type": "box",
      "corner": [
        "room_w - 495",
        "room_l - 105",
        10.0
      ],
      "length": "480",
      "width": "95",
      "height": "room_h - 30",
      "operation": "new_body"
    },
    {
      "id": 22,
      "name": "Box_Walnut_Headboard",
      "suppressed": false,
      "body_names": [
        "Walnut_Headboard"
      ],
      "requested_body_names": [
        "Walnut_Headboard"
      ],
      "param_names": [
        "d64",
        "d65",
        "d66"
      ],
      "type": "box",
      "corner": [
        "room_w - 160",
        3070.0,
        0.0
      ],
      "length": "160",
      "width": "1500",
      "height": "1140",
      "operation": "new_body"
    },
    {
      "id": 23,
      "name": "Cut_Headboard_Cubby",
      "suppressed": false,
      "param_names": [
        "d67",
        "d68",
        "d69"
      ],
      "participants": [
        "Walnut_Headboard"
      ],
      "type": "box",
      "corner": [
        "room_w - 160",
        3130.0,
        830.0
      ],
      "length": "115",
      "width": "1320",
      "height": "240",
      "operation": "cut"
    },
    {
      "id": 24,
      "name": "Box_Bed_Base_Walnut",
      "suppressed": false,
      "body_names": [
        "Bed_Base_Walnut"
      ],
      "requested_body_names": [
        "Bed_Base_Walnut"
      ],
      "param_names": [
        "d70",
        "d71",
        "d72"
      ],
      "type": "box",
      "corner": [
        "room_w - bed_l",
        3070.0,
        0.0
      ],
      "length": "bed_l - 160",
      "width": "bed_w",
      "height": "280",
      "operation": "new_body"
    },
    {
      "id": 25,
      "name": "Box_Mattress_Charcoal_Duvet",
      "suppressed": false,
      "body_names": [
        "Mattress_Charcoal_Duvet"
      ],
      "requested_body_names": [
        "Mattress_Charcoal_Duvet"
      ],
      "param_names": [
        "d73",
        "d74",
        "d75"
      ],
      "type": "box",
      "corner": [
        "room_w - bed_l + 20",
        3090.0,
        280.0
      ],
      "length": "bed_l - 180",
      "width": "bed_w - 40",
      "height": "260",
      "operation": "new_body"
    },
    {
      "id": 26,
      "name": "Box_Waffle_Throw_Oatmeal",
      "suppressed": false,
      "body_names": [
        "Waffle_Throw_Oatmeal"
      ],
      "requested_body_names": [
        "Waffle_Throw_Oatmeal"
      ],
      "param_names": [
        "d76",
        "d77",
        "d78"
      ],
      "type": "box",
      "corner": [
        "room_w - bed_l + 20",
        3085.0,
        540.0
      ],
      "length": "540",
      "width": "bed_w - 30",
      "height": "24",
      "operation": "new_body"
    },
    {
      "id": 27,
      "name": "Box_Pillow_Cream_North",
      "suppressed": false,
      "body_names": [
        "Pillow_Cream_North"
      ],
      "requested_body_names": [
        "Pillow_Cream_North"
      ],
      "param_names": [
        "d79",
        "d80",
        "d81"
      ],
      "type": "box",
      "corner": [
        "room_w - 460",
        3850.0,
        540.0
      ],
      "length": "160",
      "width": "440",
      "height": "330",
      "operation": "new_body"
    },
    {
      "id": 28,
      "name": "Box_Pillow_Cream_South",
      "suppressed": false,
      "body_names": [
        "Pillow_Cream_South"
      ],
      "requested_body_names": [
        "Pillow_Cream_South"
      ],
      "param_names": [
        "d82",
        "d83",
        "d84"
      ],
      "type": "box",
      "corner": [
        "room_w - 460",
        3250.0,
        540.0
      ],
      "length": "160",
      "width": "440",
      "height": "330",
      "operation": "new_body"
    },
    {
      "id": 29,
      "name": "Box_Pillow_Terracotta_Lumbar",
      "suppressed": false,
      "body_names": [
        "Pillow_Terracotta_Lumbar"
      ],
      "requested_body_names": [
        "Pillow_Terracotta_Lumbar"
      ],
      "param_names": [
        "d85",
        "d86",
        "d87"
      ],
      "type": "box",
      "corner": [
        "room_w - 620",
        3530.0,
        540.0
      ],
      "length": "130",
      "width": "480",
      "height": "220",
      "operation": "new_body"
    },
    {
      "id": 30,
      "name": "Box_Warm_Horizon_Art_Frame",
      "suppressed": false,
      "body_names": [
        "Warm_Horizon_Art_Frame"
      ],
      "requested_body_names": [
        "Warm_Horizon_Art_Frame"
      ],
      "param_names": [
        "d88",
        "d89",
        "d90"
      ],
      "type": "box",
      "corner": [
        "room_w - 38",
        3330.0,
        1210.0
      ],
      "length": "38",
      "width": "art_w",
      "height": "art_h",
      "operation": "new_body"
    },
    {
      "id": 31,
      "name": "Box_Picture_Light_Brass",
      "suppressed": false,
      "body_names": [
        "Picture_Light_Brass"
      ],
      "requested_body_names": [
        "Picture_Light_Brass"
      ],
      "param_names": [
        "d91",
        "d92",
        "d93"
      ],
      "type": "box",
      "corner": [
        "room_w - 165",
        3580.0,
        2040.0
      ],
      "length": "165",
      "width": "480",
      "height": "26",
      "operation": "new_body"
    },
    {
      "id": 32,
      "name": "Box_Rug_Ivory_Geometric",
      "suppressed": false,
      "body_names": [
        "Rug_Ivory_Geometric"
      ],
      "requested_body_names": [
        "Rug_Ivory_Geometric"
      ],
      "param_names": [
        "d94",
        "d95",
        "d96"
      ],
      "type": "box",
      "corner": [860.0, 2050.0, 0.0],
      "length": "1460",
      "width": "1020",
      "height": "16",
      "operation": "new_body"
    },
    {
      "id": 33,
      "name": "Box_Bedside_Chest_2x2_Oak",
      "suppressed": false,
      "body_names": [
        "Bedside_Chest_2x2_Oak"
      ],
      "requested_body_names": [
        "Bedside_Chest_2x2_Oak"
      ],
      "param_names": [
        "d97",
        "d98",
        "d99"
      ],
      "type": "box",
      "corner": [
        "room_w - 450",
        2050.0,
        0.0
      ],
      "length": "450",
      "width": "1000",
      "height": "540",
      "operation": "new_body"
    },
    {
      "id": 34,
      "name": "Cyl_IKEA_SOLKLINT_Base",
      "suppressed": false,
      "body_names": [
        "IKEA_SOLKLINT_Base"
      ],
      "requested_body_names": [
        "IKEA_SOLKLINT_Base"
      ],
      "param_names": [
        "d100",
        "d101"
      ],
      "type": "cylinder",
      "base": [
        "room_w - 225",
        2890.0,
        540.0
      ],
      "axis": [0.0, 0.0, 1.0],
      "radius": "62",
      "height": "90",
      "operation": "new_body"
    },
    {
      "id": 35,
      "name": "Cyl_IKEA_SOLKLINT_Globe",
      "suppressed": false,
      "body_names": [
        "IKEA_SOLKLINT_Globe"
      ],
      "requested_body_names": [
        "IKEA_SOLKLINT_Globe"
      ],
      "param_names": [
        "d102",
        "d103"
      ],
      "type": "cylinder",
      "base": [
        "room_w - 225",
        2890.0,
        630.0
      ],
      "axis": [0.0, 0.0, 1.0],
      "radius": "90",
      "height": "175",
      "operation": "new_body"
    },
    {
      "id": 36,
      "name": "Box_Bedside_Folded_Throw",
      "suppressed": false,
      "body_names": [
        "Bedside_Folded_Throw"
      ],
      "requested_body_names": [
        "Bedside_Folded_Throw"
      ],
      "param_names": [
        "d104",
        "d105",
        "d106"
      ],
      "type": "box",
      "corner": [
        "room_w - 370",
        2130.0,
        540.0
      ],
      "length": "280",
      "width": "320",
      "height": "65",
      "operation": "new_body"
    },
    {
      "id": 37,
      "name": "Box_Bedside_Shelf_Oak",
      "suppressed": false,
      "body_names": [
        "Bedside_Shelf_Oak"
      ],
      "requested_body_names": [
        "Bedside_Shelf_Oak"
      ],
      "param_names": [
        "d107",
        "d108",
        "d109"
      ],
      "type": "box",
      "corner": [
        "room_w - shelf_d",
        2150.0,
        1740.0
      ],
      "length": "shelf_d",
      "width": "shelf_l",
      "height": "shelf_t",
      "operation": "new_body"
    },
    {
      "id": 38,
      "name": "Box_Leaning_Mirror_White",
      "suppressed": false,
      "body_names": [
        "Leaning_Mirror_White"
      ],
      "requested_body_names": [
        "Leaning_Mirror_White"
      ],
      "param_names": [
        "d110",
        "d111",
        "d112"
      ],
      "type": "box",
      "corner": [
        "room_w - 140",
        1595.0,
        0.0
      ],
      "length": "42",
      "width": "450",
      "height": "1540",
      "operation": "new_body"
    },
    {
      "id": 39,
      "name": "Box_Mirror_AntiTip_Strap_Brass",
      "suppressed": false,
      "body_names": [
        "Mirror_AntiTip_Strap_Brass"
      ],
      "requested_body_names": [
        "Mirror_AntiTip_Strap_Brass"
      ],
      "param_names": [
        "d113",
        "d114",
        "d115"
      ],
      "type": "box",
      "corner": [
        "room_w - 98",
        1805.0,
        1480.0
      ],
      "length": "98",
      "width": "30",
      "height": "14",
      "operation": "new_body"
    },
    {
      "id": 40,
      "name": "Cyl_Snake_Plant_Wood_Stand",
      "suppressed": false,
      "body_names": [
        "Snake_Plant_Wood_Stand"
      ],
      "requested_body_names": [
        "Snake_Plant_Wood_Stand"
      ],
      "param_names": [
        "d116",
        "d117"
      ],
      "type": "cylinder",
      "base": [
        "room_w - 260",
        1420.0,
        0.0
      ],
      "axis": [0.0, 0.0, 1.0],
      "radius": "118",
      "height": "130",
      "operation": "new_body"
    },
    {
      "id": 41,
      "name": "Cyl_Snake_Plant_Pot_70cm",
      "suppressed": false,
      "body_names": [
        "Snake_Plant_Pot_70cm"
      ],
      "requested_body_names": [
        "Snake_Plant_Pot_70cm"
      ],
      "param_names": [
        "d118",
        "d119"
      ],
      "type": "cylinder",
      "base": [
        "room_w - 260",
        1420.0,
        130.0
      ],
      "axis": [0.0, 0.0, 1.0],
      "radius": "120",
      "height": "200",
      "operation": "new_body"
    },
    {
      "id": 42,
      "name": "Cyl_Snake_Plant_Foliage",
      "suppressed": false,
      "body_names": [
        "Snake_Plant_Foliage"
      ],
      "requested_body_names": [
        "Snake_Plant_Foliage"
      ],
      "param_names": [
        "d120",
        "d121"
      ],
      "type": "cylinder",
      "base": [
        "room_w - 260",
        1420.0,
        330.0
      ],
      "axis": [0.0, 0.0, 1.0],
      "radius": "90",
      "height": "550",
      "operation": "new_body"
    },
    {
      "id": 43,
      "name": "Box_East_Bay_Shelf_Oak",
      "suppressed": false,
      "body_names": [
        "East_Bay_Shelf_Oak"
      ],
      "requested_body_names": [
        "East_Bay_Shelf_Oak"
      ],
      "param_names": [
        "d122",
        "d123",
        "d124"
      ],
      "type": "box",
      "corner": [
        "room_w - shelf_d",
        440.0,
        1740.0
      ],
      "length": "shelf_d",
      "width": "shelf_l",
      "height": "shelf_t",
      "operation": "new_body"
    },
    {
      "id": 44,
      "name": "Box_Bedroom_Door_Closed",
      "suppressed": false,
      "body_names": [
        "Bedroom_Door_Closed"
      ],
      "requested_body_names": [
        "Bedroom_Door_Closed"
      ],
      "param_names": [
        "d125",
        "d126",
        "d127"
      ],
      "type": "box",
      "corner": [26.0, -48.0, 2.0],
      "length": "762",
      "width": "44",
      "height": "2040",
      "operation": "new_body"
    },
    {
      "id": 45,
      "name": "Box_West_Pedal_Bin",
      "suppressed": false,
      "body_names": [
        "West_Pedal_Bin"
      ],
      "requested_body_names": [
        "West_Pedal_Bin"
      ],
      "param_names": [
        "d128",
        "d129",
        "d130"
      ],
      "type": "box",
      "corner": [0.0, 948.0, 0.0],
      "length": "360",
      "width": "240",
      "height": "650",
      "operation": "new_body"
    },
    {
      "id": 46,
      "name": "Box_West_Oak_Chest_4Drawer",
      "suppressed": false,
      "body_names": [
        "West_Oak_Chest_4Drawer"
      ],
      "requested_body_names": [
        "West_Oak_Chest_4Drawer"
      ],
      "param_names": [
        "d131",
        "d132",
        "d133"
      ],
      "type": "box",
      "corner": [70.0, 1208.0, 0.0],
      "length": "360",
      "width": "400",
      "height": "960",
      "operation": "new_body"
    },
    {
      "id": 47,
      "name": "Cyl_West_Chest_Pothos_Pot",
      "suppressed": false,
      "body_names": [
        "West_Chest_Pothos_Pot"
      ],
      "requested_body_names": [
        "West_Chest_Pothos_Pot"
      ],
      "param_names": [
        "d134",
        "d135"
      ],
      "type": "cylinder",
      "base": [250.0, 1408.0, 960.0],
      "axis": [0.0, 0.0, 1.0],
      "radius": "68",
      "height": "120",
      "operation": "new_body"
    },
    {
      "id": 48,
      "name": "Box_Wardrobe_2Section_Carcass",
      "suppressed": false,
      "body_names": [
        "Wardrobe_2Section_Carcass"
      ],
      "requested_body_names": [
        "Wardrobe_2Section_Carcass"
      ],
      "param_names": [
        "d136",
        "d137",
        "d138"
      ],
      "type": "box",
      "corner": [0.0, 1608.0, 0.0],
      "length": "560",
      "width": "1200",
      "height": "2120",
      "operation": "new_body"
    },
    {
      "id": 49,
      "name": "Box_Wardrobe_Section1_Front",
      "suppressed": false,
      "body_names": [
        "Wardrobe_Section1_Front"
      ],
      "requested_body_names": [
        "Wardrobe_Section1_Front"
      ],
      "param_names": [
        "d139",
        "d140",
        "d141"
      ],
      "type": "box",
      "corner": [560.0, 1618.0, 10.0],
      "length": "22",
      "width": "580",
      "height": "2100",
      "operation": "new_body"
    },
    {
      "id": 50,
      "name": "Box_Wardrobe_Section2_Front",
      "suppressed": false,
      "body_names": [
        "Wardrobe_Section2_Front"
      ],
      "requested_body_names": [
        "Wardrobe_Section2_Front"
      ],
      "param_names": [
        "d142",
        "d143",
        "d144"
      ],
      "type": "box",
      "corner": [560.0, 2218.0, 10.0],
      "length": "22",
      "width": "580",
      "height": "2100",
      "operation": "new_body"
    },
    {
      "id": 51,
      "name": "Box_Arlington_Radiator_Cover_Body",
      "suppressed": false,
      "body_names": [
        "Arlington_Radiator_Cover_Body"
      ],
      "requested_body_names": [
        "Arlington_Radiator_Cover_Body"
      ],
      "param_names": [
        "d145",
        "d146",
        "d147"
      ],
      "type": "box",
      "corner": [0.0, 3260.0, 0.0],
      "length": "200",
      "width": "1120",
      "height": "800",
      "operation": "new_body"
    },
    {
      "id": 52,
      "name": "Box_Arlington_Radiator_Cover_OakTop",
      "suppressed": false,
      "body_names": [
        "Arlington_Radiator_Cover_OakTop"
      ],
      "requested_body_names": [
        "Arlington_Radiator_Cover_OakTop"
      ],
      "param_names": [
        "d148",
        "d149",
        "d150"
      ],
      "type": "box",
      "corner": [0.0, 3230.0, 800.0],
      "length": "230",
      "width": "1180",
      "height": "35",
      "operation": "new_body"
    },
    {
      "id": 53,
      "name": "Cyl_Radiator_Ivy_Pot",
      "suppressed": false,
      "body_names": [
        "Radiator_Ivy_Pot"
      ],
      "requested_body_names": [
        "Radiator_Ivy_Pot"
      ],
      "param_names": [
        "d151",
        "d152"
      ],
      "type": "cylinder",
      "base": [115.0, 4290.0, 835.0],
      "axis": [0.0, 0.0, 1.0],
      "radius": "65",
      "height": "120",
      "operation": "new_body"
    },
    {
      "id": 54,
      "name": "Box_Soundbar_Black",
      "suppressed": false,
      "body_names": [
        "Soundbar_Black"
      ],
      "requested_body_names": [
        "Soundbar_Black"
      ],
      "param_names": [
        "d153",
        "d154",
        "d155"
      ],
      "type": "box",
      "corner": [0.0, 3380.0, 980.0],
      "length": "80",
      "width": "880",
      "height": "65",
      "operation": "new_body"
    },
    {
      "id": 55,
      "name": "Box_OLED_TV_55",
      "suppressed": false,
      "body_names": [
        "OLED_TV_55"
      ],
      "requested_body_names": [
        "OLED_TV_55"
      ],
      "param_names": [
        "d156",
        "d157",
        "d158"
      ],
      "type": "box",
      "corner": [20.0, 3205.0, 1100.0],
      "length": "40",
      "width": "1230",
      "height": "700",
      "operation": "new_body"
    },
    {
      "id": 56,
      "name": "Cyl_Monstera_Basket_NW",
      "suppressed": false,
      "body_names": [
        "Monstera_Basket_NW"
      ],
      "requested_body_names": [
        "Monstera_Basket_NW"
      ],
      "param_names": [
        "d159",
        "d160"
      ],
      "type": "cylinder",
      "base": [435.0, 4560.0, 0.0],
      "axis": [0.0, 0.0, 1.0],
      "radius": "140",
      "height": "240",
      "operation": "new_body"
    },
    {
      "id": 57,
      "name": "Cyl_Monstera_Foliage_NW",
      "suppressed": false,
      "body_names": [
        "Monstera_Foliage_NW"
      ],
      "requested_body_names": [
        "Monstera_Foliage_NW"
      ],
      "param_names": [
        "d161",
        "d162"
      ],
      "type": "cylinder",
      "base": [435.0, 4560.0, 240.0],
      "axis": [0.0, 0.0, 1.0],
      "radius": "185",
      "height": "560",
      "operation": "new_body"
    },
    {
      "id": 58,
      "name": "Cyl_Floor_Uplight_GU10",
      "suppressed": false,
      "body_names": [
        "Floor_Uplight_GU10"
      ],
      "requested_body_names": [
        "Floor_Uplight_GU10"
      ],
      "param_names": [
        "d163",
        "d164"
      ],
      "type": "cylinder",
      "base": [75.0, 4710.0, 0.0],
      "axis": [0.0, 0.0, 1.0],
      "radius": "45",
      "height": "150",
      "operation": "new_body"
    },
    {
      "id": 59,
      "name": "Box_ALEX_Drawers_West",
      "suppressed": false,
      "body_names": [
        "ALEX_Drawers_West"
      ],
      "requested_body_names": [
        "ALEX_Drawers_West"
      ],
      "param_names": [
        "d165",
        "d166",
        "d167"
      ],
      "type": "box",
      "corner": [885.0, 40.0, 0.0],
      "length": "360",
      "width": "620",
      "height": "700",
      "operation": "new_body"
    },
    {
      "id": 60,
      "name": "Box_ALEX_Drawers_East",
      "suppressed": false,
      "body_names": [
        "ALEX_Drawers_East"
      ],
      "requested_body_names": [
        "ALEX_Drawers_East"
      ],
      "param_names": [
        "d168",
        "d169",
        "d170"
      ],
      "type": "box",
      "corner": [
        "room_w - 395",
        40.0,
        0.0
      ],
      "length": "360",
      "width": "620",
      "height": "700",
      "operation": "new_body"
    },
    {
      "id": 61,
      "name": "Box_PC_Desk_Oak_Top",
      "suppressed": false,
      "body_names": [
        "PC_Desk_Oak_Top"
      ],
      "requested_body_names": [
        "PC_Desk_Oak_Top"
      ],
      "param_names": [
        "d171",
        "d172",
        "d173"
      ],
      "type": "box",
      "corner": [
        "room_w - desk_w - 20",
        0.0,
        700.0
      ],
      "length": "desk_w",
      "width": "desk_d",
      "height": "42",
      "operation": "new_body"
    },
    {
      "id": 62,
      "name": "Box_PC_Tower_White",
      "suppressed": false,
      "body_names": [
        "PC_Tower_White"
      ],
      "requested_body_names": [
        "PC_Tower_White"
      ],
      "param_names": [
        "d174",
        "d175",
        "d176"
      ],
      "type": "box",
      "corner": [
        "room_w - 280",
        140.0,
        "desk_h"
      ],
      "length": "230",
      "width": "450",
      "height": "460",
      "operation": "new_body"
    },
    {
      "id": 63,
      "name": "Box_Monitor_Lower_Ultrawide",
      "suppressed": false,
      "body_names": [
        "Monitor_Lower_Ultrawide"
      ],
      "requested_body_names": [
        "Monitor_Lower_Ultrawide"
      ],
      "param_names": [
        "d177",
        "d178",
        "d179"
      ],
      "type": "box",
      "corner": [1440.0, 160.0, 840.0],
      "length": "800",
      "width": "35",
      "height": "360",
      "operation": "new_body"
    },
    {
      "id": 64,
      "name": "Box_Monitor_Upper_27in",
      "suppressed": false,
      "body_names": [
        "Monitor_Upper_27in"
      ],
      "requested_body_names": [
        "Monitor_Upper_27in"
      ],
      "param_names": [
        "d180",
        "d181",
        "d182"
      ],
      "type": "box",
      "corner": [1560.0, 160.0, 1230.0],
      "length": "560",
      "width": "30",
      "height": "300",
      "operation": "new_body"
    },
    {
      "id": 65,
      "name": "Box_Desk_Command_Mirror_Brass",
      "suppressed": false,
      "body_names": [
        "Desk_Command_Mirror_Brass"
      ],
      "requested_body_names": [
        "Desk_Command_Mirror_Brass"
      ],
      "param_names": [
        "d183",
        "d184",
        "d185"
      ],
      "type": "box",
      "corner": [
        1160.0,
        220.0,
        "desk_h"
      ],
      "length": "140",
      "width": "18",
      "height": "180",
      "operation": "new_body"
    },
    {
      "id": 66,
      "name": "Cyl_Secretlab_Chair_Base",
      "suppressed": false,
      "body_names": [
        "Secretlab_Chair_Base"
      ],
      "requested_body_names": [
        "Secretlab_Chair_Base"
      ],
      "param_names": [
        "d186",
        "d187"
      ],
      "type": "cylinder",
      "base": [1800.0, 970.0, 0.0],
      "axis": [0.0, 0.0, 1.0],
      "radius": "250",
      "height": "70",
      "operation": "new_body"
    },
    {
      "id": 67,
      "name": "Cyl_Secretlab_Chair_Stem",
      "suppressed": false,
      "body_names": [
        "Secretlab_Chair_Stem"
      ],
      "requested_body_names": [
        "Secretlab_Chair_Stem"
      ],
      "param_names": [
        "d188",
        "d189"
      ],
      "type": "cylinder",
      "base": [1800.0, 970.0, 70.0],
      "axis": [0.0, 0.0, 1.0],
      "radius": "32",
      "height": "350",
      "operation": "new_body"
    },
    {
      "id": 68,
      "name": "Box_Secretlab_Chair_Seat",
      "suppressed": false,
      "body_names": [
        "Secretlab_Chair_Seat"
      ],
      "requested_body_names": [
        "Secretlab_Chair_Seat"
      ],
      "param_names": [
        "d190",
        "d191",
        "d192"
      ],
      "type": "box",
      "corner": [1560.0, 740.0, 420.0],
      "length": "480",
      "width": "470",
      "height": "80",
      "operation": "new_body"
    },
    {
      "id": 69,
      "name": "Box_Secretlab_Chair_Back",
      "suppressed": false,
      "body_names": [
        "Secretlab_Chair_Back"
      ],
      "requested_body_names": [
        "Secretlab_Chair_Back"
      ],
      "param_names": [
        "d193",
        "d194",
        "d195"
      ],
      "type": "box",
      "corner": [1570.0, 1130.0, 500.0],
      "length": "460",
      "width": "90",
      "height": "760",
      "operation": "new_body"
    },
    {
      "id": 70,
      "name": "Box_Desk_Shelf_Upper_Oak",
      "suppressed": false,
      "body_names": [
        "Desk_Shelf_Upper_Oak"
      ],
      "requested_body_names": [
        "Desk_Shelf_Upper_Oak"
      ],
      "param_names": [
        "d196",
        "d197",
        "d198"
      ],
      "type": "box",
      "corner": [1820.0, 0.0, 1920.0],
      "length": "shelf_l",
      "width": "shelf_d",
      "height": "shelf_t",
      "operation": "new_body"
    },
    {
      "id": 71,
      "name": "Box_Desk_Shelf_Lower_Oak",
      "suppressed": false,
      "body_names": [
        "Desk_Shelf_Lower_Oak"
      ],
      "requested_body_names": [
        "Desk_Shelf_Lower_Oak"
      ],
      "param_names": [
        "d199",
        "d200",
        "d201"
      ],
      "type": "box",
      "corner": [1120.0, 0.0, 1620.0],
      "length": "shelf_l",
      "width": "shelf_d",
      "height": "shelf_t",
      "operation": "new_body"
    },
    {
      "id": 72,
      "name": "Cyl_Pendant_Bed_Drum",
      "suppressed": false,
      "body_names": [
        "Pendant_Bed_Drum"
      ],
      "requested_body_names": [
        "Pendant_Bed_Drum"
      ],
      "param_names": [
        "d202",
        "d203"
      ],
      "type": "cylinder",
      "base": [
        "room_w / 2",
        3650.0,
        2050.0
      ],
      "axis": [0.0, 0.0, 1.0],
      "radius": "205",
      "height": "220",
      "operation": "new_body"
    },
    {
      "id": 73,
      "name": "Cyl_Pendant_Desk_Drum",
      "suppressed": false,
      "body_names": [
        "Pendant_Desk_Drum"
      ],
      "requested_body_names": [
        "Pendant_Desk_Drum"
      ],
      "param_names": [
        "d204",
        "d205"
      ],
      "type": "cylinder",
      "base": [
        "room_w / 2",
        1450.0,
        2050.0
      ],
      "axis": [0.0, 0.0, 1.0],
      "radius": "205",
      "height": "220",
      "operation": "new_body"
    }
  ],
  "next_id": 74,
  "next_component_color_index": 0,
  "appearances": {
    "bodies": {
      "ALEX_Drawers_East": {
        "name": "Custom",
        "color": [244, 241, 236],
        "opacity": 1.0
      },
      "ALEX_Drawers_West": {
        "name": "Custom",
        "color": [244, 241, 236],
        "opacity": 1.0
      },
      "Arlington_Radiator_Cover_Body": {
        "name": "Custom",
        "color": [244, 241, 236],
        "opacity": 1.0
      },
      "Arlington_Radiator_Cover_OakTop": {
        "name": "Custom",
        "color": [184, 137, 88],
        "opacity": 1.0
      },
      "Bed_Base_Walnut": {
        "name": "Custom",
        "color": [82, 55, 38],
        "opacity": 1.0
      },
      "Bedroom_Door_Closed": {
        "name": "Custom",
        "color": [244, 241, 236],
        "opacity": 1.0
      },
      "Bedside_Chest_2x2_Oak": {
        "name": "Custom",
        "color": [184, 137, 88],
        "opacity": 1.0
      },
      "Bedside_Folded_Throw": {
        "name": "Custom",
        "color": [230, 220, 203],
        "opacity": 1.0
      },
      "Bedside_Shelf_Oak": {
        "name": "Custom",
        "color": [184, 137, 88],
        "opacity": 1.0
      },
      "Desk_Command_Mirror_Brass": {
        "name": "Custom",
        "color": [201, 159, 84],
        "opacity": 1.0
      },
      "Desk_Shelf_Lower_Oak": {
        "name": "Custom",
        "color": [184, 137, 88],
        "opacity": 1.0
      },
      "Desk_Shelf_Upper_Oak": {
        "name": "Custom",
        "color": [184, 137, 88],
        "opacity": 1.0
      },
      "East_Bay_Shelf_Oak": {
        "name": "Custom",
        "color": [184, 137, 88],
        "opacity": 1.0
      },
      "East_Structural_Pillar": {
        "name": "Custom",
        "color": [238, 232, 223],
        "opacity": 1.0
      },
      "East_Wall": {
        "name": "Custom",
        "color": [238, 232, 223],
        "opacity": 1.0
      },
      "Floor_Carpet": {
        "name": "Custom",
        "color": [122, 112, 103],
        "opacity": 1.0
      },
      "Floor_Uplight_GU10": {
        "name": "Custom",
        "color": [20, 21, 24],
        "opacity": 1.0
      },
      "IKEA_SOLKLINT_Base": {
        "name": "Custom",
        "color": [201, 159, 84],
        "opacity": 1.0
      },
      "IKEA_SOLKLINT_Globe": {
        "name": "Custom",
        "color": [255, 228, 184],
        "opacity": 1.0
      },
      "Leaning_Mirror_White": {
        "name": "Custom",
        "color": [244, 241, 236],
        "opacity": 1.0
      },
      "Mattress_Charcoal_Duvet": {
        "name": "Custom",
        "color": [56, 58, 62],
        "opacity": 1.0
      },
      "Mirror_AntiTip_Strap_Brass": {
        "name": "Custom",
        "color": [201, 159, 84],
        "opacity": 1.0
      },
      "Monitor_Lower_Ultrawide": {
        "name": "Custom",
        "color": [20, 21, 24],
        "opacity": 1.0
      },
      "Monitor_Upper_27in": {
        "name": "Custom",
        "color": [20, 21, 24],
        "opacity": 1.0
      },
      "Monstera_Basket_NW": {
        "name": "Custom",
        "color": [184, 137, 88],
        "opacity": 1.0
      },
      "Monstera_Foliage_NW": {
        "name": "Custom",
        "color": [53, 104, 56],
        "opacity": 1.0
      },
      "North_Curtain_Left": {
        "name": "Custom",
        "color": [163, 144, 124],
        "opacity": 1.0
      },
      "North_Curtain_Right": {
        "name": "Custom",
        "color": [163, 144, 124],
        "opacity": 1.0
      },
      "North_Glass_East": {
        "name": "Custom",
        "color": [43, 62, 85],
        "opacity": 1.0
      },
      "North_Glass_West_Lower": {
        "name": "Custom",
        "color": [43, 62, 85],
        "opacity": 1.0
      },
      "North_Glass_West_Upper": {
        "name": "Custom",
        "color": [43, 62, 85],
        "opacity": 1.0
      },
      "North_Wall_ReturnE": {
        "name": "Custom",
        "color": [238, 232, 223],
        "opacity": 1.0
      },
      "North_Wall_ReturnW": {
        "name": "Custom",
        "color": [238, 232, 223],
        "opacity": 1.0
      },
      "North_Window_Header": {
        "name": "Custom",
        "color": [244, 241, 236],
        "opacity": 1.0
      },
      "North_Window_JambE": {
        "name": "Custom",
        "color": [244, 241, 236],
        "opacity": 1.0
      },
      "North_Window_JambW": {
        "name": "Custom",
        "color": [244, 241, 236],
        "opacity": 1.0
      },
      "North_Window_Mullion": {
        "name": "Custom",
        "color": [244, 241, 236],
        "opacity": 1.0
      },
      "North_Window_Sill": {
        "name": "Custom",
        "color": [244, 241, 236],
        "opacity": 1.0
      },
      "North_Window_TransomW": {
        "name": "Custom",
        "color": [244, 241, 236],
        "opacity": 1.0
      },
      "OLED_TV_55": {
        "name": "Custom",
        "color": [20, 21, 24],
        "opacity": 1.0
      },
      "PC_Desk_Oak_Top": {
        "name": "Custom",
        "color": [184, 137, 88],
        "opacity": 1.0
      },
      "PC_Tower_White": {
        "name": "Custom",
        "color": [244, 241, 236],
        "opacity": 1.0
      },
      "Pendant_Bed_Drum": {
        "name": "Custom",
        "color": [224, 196, 151],
        "opacity": 1.0
      },
      "Pendant_Desk_Drum": {
        "name": "Custom",
        "color": [224, 196, 151],
        "opacity": 1.0
      },
      "Picture_Light_Brass": {
        "name": "Custom",
        "color": [201, 159, 84],
        "opacity": 1.0
      },
      "Pillow_Cream_North": {
        "name": "Custom",
        "color": [230, 220, 203],
        "opacity": 1.0
      },
      "Pillow_Cream_South": {
        "name": "Custom",
        "color": [230, 220, 203],
        "opacity": 1.0
      },
      "Pillow_Terracotta_Lumbar": {
        "name": "Custom",
        "color": [184, 91, 61],
        "opacity": 1.0
      },
      "Radiator_Ivy_Pot": {
        "name": "Custom",
        "color": [216, 208, 196],
        "opacity": 1.0
      },
      "Rug_Ivory_Geometric": {
        "name": "Custom",
        "color": [230, 220, 203],
        "opacity": 1.0
      },
      "Secretlab_Chair_Back": {
        "name": "Custom",
        "color": [107, 109, 114],
        "opacity": 1.0
      },
      "Secretlab_Chair_Base": {
        "name": "Custom",
        "color": [20, 21, 24],
        "opacity": 1.0
      },
      "Secretlab_Chair_Seat": {
        "name": "Custom",
        "color": [107, 109, 114],
        "opacity": 1.0
      },
      "Secretlab_Chair_Stem": {
        "name": "Custom",
        "color": [20, 21, 24],
        "opacity": 1.0
      },
      "Snake_Plant_Foliage": {
        "name": "Custom",
        "color": [53, 104, 56],
        "opacity": 1.0
      },
      "Snake_Plant_Pot_70cm": {
        "name": "Custom",
        "color": [20, 21, 24],
        "opacity": 1.0
      },
      "Soundbar_Black": {
        "name": "Custom",
        "color": [20, 21, 24],
        "opacity": 1.0
      },
      "South_Wall_DeskSide": {
        "name": "Custom",
        "color": [238, 232, 223],
        "opacity": 1.0
      },
      "South_Wall_DoorLintel": {
        "name": "Custom",
        "color": [238, 232, 223],
        "opacity": 1.0
      },
      "Waffle_Throw_Oatmeal": {
        "name": "Custom",
        "color": [230, 220, 203],
        "opacity": 1.0
      },
      "Walnut_Headboard": {
        "name": "Custom",
        "color": [82, 55, 38],
        "opacity": 1.0
      },
      "Wardrobe_2Section_Carcass": {
        "name": "Custom",
        "color": [45, 44, 46],
        "opacity": 1.0
      },
      "Wardrobe_Section1_Front": {
        "name": "Custom",
        "color": [244, 241, 236],
        "opacity": 1.0
      },
      "Wardrobe_Section2_Front": {
        "name": "Custom",
        "color": [244, 241, 236],
        "opacity": 1.0
      },
      "Warm_Horizon_Art_Frame": {
        "name": "Custom",
        "color": [184, 91, 61],
        "opacity": 1.0
      },
      "West_Chest_Pothos_Pot": {
        "name": "Custom",
        "color": [216, 208, 196],
        "opacity": 1.0
      },
      "West_Oak_Chest_4Drawer": {
        "name": "Custom",
        "color": [184, 137, 88],
        "opacity": 1.0
      },
      "West_Wall_Lower": {
        "name": "Custom",
        "color": [238, 232, 223],
        "opacity": 1.0
      },
      "West_Wall_Upper": {
        "name": "Custom",
        "color": [238, 232, 223],
        "opacity": 1.0
      }
    }
  },
  "named_views": [
    {
      "name": "Dollhouse",
      "target": [1405.0, 2435.0, 900.0],
      "yaw": 0.72,
      "pitch": 0.56,
      "distance": 7100.0,
      "fov": 0.72,
      "roll": 0.0,
      "up": "z"
    },
    {
      "name": "Bed_Wall",
      "target": [2400.0, 3000.0, 1150.0],
      "yaw": -1.57,
      "pitch": 0.08,
      "distance": 3600.0,
      "fov": 0.78,
      "roll": 0.0,
      "up": "z"
    },
    {
      "name": "PC_Desk",
      "target": [1800.0, 350.0, 1150.0],
      "yaw": 3.05,
      "pitch": 0.12,
      "distance": 3200.0,
      "fov": 0.78,
      "roll": 0.0,
      "up": "z"
    }
  ]
}