export const intake=[
  {
    "id": "W72-D268",
    "source": "DOW-UAP-D268",
    "agency": "US Navy",
    "date": "2013-11-18",
    "time": "1255 local; zone R as printed",
    "area": "W-72 Air 1A/1B",
    "location": "Hazard location 36°32′N 75°20′W",
    "channels": [
      "airborne radar",
      "visual"
    ],
    "summary": "Pilot tracked a small white aircraft with approximately five-foot wingspan for about one hour. Initial radar indication Mach 0.1 at 12,000 ft.",
    "boundary": "Pilot assessed it as a UAS; operator not identified. Controlling facility did not obtain a correlated return. Not evidence of extraordinary performance.",
    "target": "Original radar track, range-control log and UAS coordination records",
    "locator": "General information F–I; environment §3"
  },
  {
    "id": "W72-D270",
    "source": "DOW-UAP-D270",
    "agency": "US Navy",
    "date": "2014-04-23",
    "time": "2251 local; zone R as printed",
    "area": "W-72 Air 2A/2B",
    "location": "Hazard location 36°16′28″N 75°24′04″W",
    "channels": [
      "airborne radar",
      "FLIR"
    ],
    "summary": "Two returns indicated Mach 0 at 12,000 and 15,000 ft, with IR observations. Two additional non-radar-significant objects crossed the FLIR field rapidly.",
    "boundary": "No calibrated speed or continuous track for the additional objects. Do not conflate the four contacts or infer a stationary object was hovering in still air.",
    "target": "Native radar/FLIR data, time synchronization and environmental data",
    "locator": "General information F–I; environment §3"
  },
  {
    "id": "W72-D272",
    "source": "DOW-UAP-D272",
    "agency": "US Navy",
    "date": "2014-04-24",
    "time": "1247 local; zone R as printed",
    "area": "W-72 1C",
    "location": "Hazard location 36°22′22″N 74°01′36″W",
    "channels": [
      "airborne radar",
      "CATM-9X tracking"
    ],
    "summary": "Two aircrews maintained stable radar and CATM-9X tracks on a return indicated at Mach 0 and 11,000 ft. Neither visually acquired it.",
    "boundary": "Same reporting squadron as D270, separate date and hazard location; object identity and relationship not established.",
    "target": "Native tracks, sensor metadata and range-control logs",
    "locator": "General information F–I; environment §3"
  },
  {
    "id": "W72-D001",
    "source": "FAA-UAP-D001",
    "agency": "FAA / military reporting chain",
    "date": "2015-11-24",
    "time": "Report header 02:52; entry 2152; time basis not reconciled",
    "area": "W-72",
    "location": "Reported 3639.57N 7517.54W",
    "channels": [
      "pilot reports",
      "radar reported",
      "helmet camera alleged"
    ],
    "summary": "Two aircraft reportedly saw six small dark basketball-sized objects. The reporting facility described reports over the preceding week and a half; helmet-camera footage was alleged.",
    "boundary": "FAA summary relays military reports. Header date differs from the earlier event date referenced in D003/D004; D002 references 25 Nov. Original footage not supplied.",
    "target": "Helmet-camera original if recorded, radar logs, FAA incident history and military incident identifiers",
    "locator": "Page 1, remarks"
  },
  {
    "id": "W72-D002",
    "source": "FAA-UAP-D002",
    "agency": "FAA / military reporting chain",
    "date": "2016-01-12",
    "time": "Report header 23:23; additional entry 2040",
    "area": "W-72 A/B",
    "location": "Coordinate strings partly incomplete or ambiguous in extracted text",
    "channels": [
      "pilot reports"
    ],
    "summary": "Pilot reported a basketball-sized object moving east; later report described two or more slowly moving silver objects.",
    "boundary": "Same or similar object is unresolved; no instrumented speed or original sensor data in packet. Prior event is dated 25 Nov 2015 in this report.",
    "target": "Original incident entries, location notation and underlying pilot reports",
    "locator": "Page 1, remarks"
  },
  {
    "id": "W72-D003",
    "source": "FAA-UAP-D003",
    "agency": "FAA / military reporting chain",
    "date": "2016-01-21",
    "time": "Report header 20:04; update 1652",
    "area": "W-72",
    "location": "Previous location; no exact point in text",
    "channels": [
      "pilot reports",
      "radar reported"
    ],
    "summary": "A basketball-sized westbound object reportedly traveled Mach 1.1 at 14,000–17,000 ft; update described 8–10 additional objects.",
    "boundary": "Speed is reported rather than independently reconstructed. Explicitly references 12 Jan and 23 Nov incidents.",
    "target": "Original radar and speed calculation, contact IDs and time-stamped reports",
    "locator": "Page 1, remarks"
  },
  {
    "id": "W72-D004",
    "source": "FAA-UAP-D004",
    "agency": "FAA / military reporting chain",
    "date": "2016-02-03",
    "time": "Report header 21:27",
    "area": "W-72",
    "location": "Same location referenced; no exact point in text",
    "channels": [
      "pilot reports",
      "radar reported"
    ],
    "summary": "Multiple basketball-sized westbound objects reportedly moved very fast at or below FL210.",
    "boundary": "No measured speed is provided. Explicitly references 21 Jan, 12 Jan and 23 Nov; these are not new independent accounts of those dates.",
    "target": "Native radar tracks, incident links and range-control records",
    "locator": "Page 1, remarks"
  }
];
export const intakeReferences=[
  {
    "from": "W72-D002",
    "to": "W72-D001",
    "kind": "possible prior-event reference",
    "note": "D002 cites 25 Nov; D001 header 24 Nov. Unreconciled."
  },
  {
    "from": "W72-D003",
    "to": "W72-D002",
    "kind": "explicit prior-event date",
    "note": "12 Jan 2016"
  },
  {
    "from": "W72-D003",
    "to": "W72-D001",
    "kind": "possible prior-event reference",
    "note": "D003 cites 23 Nov; D001 header 24 Nov."
  },
  {
    "from": "W72-D004",
    "to": "W72-D003",
    "kind": "explicit prior-event date",
    "note": "21 Jan 2016"
  },
  {
    "from": "W72-D004",
    "to": "W72-D002",
    "kind": "explicit prior-event date",
    "note": "12 Jan 2016"
  },
  {
    "from": "W72-D004",
    "to": "W72-D001",
    "kind": "possible prior-event reference",
    "note": "D004 cites 23 Nov; D001 header 24 Nov."
  }
];
