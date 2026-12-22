# ADA examples for Lift <UX type="tabPanel">

---

## ADA FIX (tabPanel) from app/src/Pages/ClaimantHome/#Index.root.jsx
BEFORE:
```jsx
                                        bordered={false}
                                        responsive="{true}"></UX>
                                </UX>

                                <UX tabTitleKey="notstarted" type="tabPanel">
                                    <UX
                                        col-data-keys="rqstWkDt,pmtStatusDesc"
                                        col-header-keys="certificationweeklbl,statuslbl"
                                        datacollection="pendWeek"
                                        emptymsg-key="Empty_message"
                                        ariaLabelText={Util.getLabelValue('weeklycertificationslblnotstarted')}
                                        hover={false}
                                        keyfield="$id"
                                        customContent={{
                                            certificationweeklbl: CertificationWeek,
                                            statuslbl: formattedStatus,
                                        }}
```
AFTER (ADA compliant):
```jsx
                                        bordered={false}
                                        responsive="{true}"></UX>
                                </UX>

                                <UX tabTitleKey="notstarted" type="tabPanel">
                                    <UX
                                        id="claimanthome-weeklycertificationdatatable-notstarted"
                                        col-data-keys="rqstWkDt,pmtStatusDesc"
                                        col-header-keys="certificationweeklbl,statuslbl"
                                        datacollection="pendWeek"
                                        emptymsg-key="Empty_message"
                                        ariaLabelText={Util.getLabelValue('claimanthomeWeeksAvailableCaption')}
                                        hover={false}
                                        keyfield="$id"
                                        customContent={{
                                            certificationweeklbl: CertificationWeek,
                                            statuslbl: formattedStatus,
                                        }}
```

---

## ADA FIX (tabPanel) from app/src/Pages/ClaimantHome/#Index.root.jsx
BEFORE:
```jsx
                                <UX tabTitleKey="notstarted" type="tabPanel">
                                    <UX
                                        col-data-keys="rqstWkDt,pmtStatusDesc"
                                        col-header-keys="certificationweeklbl,statuslbl"
                                        datacollection="pendWeek"
                                        emptymsg-key="Empty_message"
                                        ariaLabelText={Util.getLabelValue('weeklycertificationslbl') + " " + Util.getLabelValue('status')}
                                        hover={false}
                                        keyfield="$id"
                                        customContent={{
                                            certificationweeklbl: CertificationWeek,
                                            statuslbl: formattedStatus,
                                        }}
```
AFTER (ADA compliant):
```jsx
                                <UX tabTitleKey="notstarted" type="tabPanel">
                                    <UX
                                        col-data-keys="rqstWkDt,pmtStatusDesc"
                                        col-header-keys="certificationweeklbl,statuslbl"
                                        datacollection="pendWeek"
                                        emptymsg-key="Empty_message"
                                        ariaLabelText={Util.getLabelValue('weeklycertificationslblnotstarted')}
                                        hover={false}
                                        keyfield="$id"
                                        customContent={{
                                            certificationweeklbl: CertificationWeek,
                                            statuslbl: formattedStatus,
                                        }}
```

---

## ADA FIX (tabPanel) from app/src/Pages/ClaimantHome/#Index.root.jsx
BEFORE:
```jsx
                    <UX type="row" className="mt-3 pl-2">
                        <UX
                            type="header"
                            id="weekCert"
                            size="2"
                            labelKey="weeklycertificationslbl"></UX>
                        <UX
                            linkWith="weekCert"
                            position="top"
                            ariaLabel={Util.getLabelValue('weeklycertificationslbl') + Util.getLabelValue('tooltip') + Util.getLabelValue('weeklycertificationtooltiplbl')}
                            type="tooltip"
                            tooltipIcon="fa fa-info-circle remove-background-color"
                            labelKey="weeklycertificationtooltiplbl"></UX>
                    </UX>
                    <UX type="row" className="pl-2">
                        <UX type="column" className="col-xl-12 col-lg-12 col-md-12 col-12 pl-0">
                            <UX id="tabbed_section_1" type="tabbedSection">
                                <UX tabTitleKey="all" type="tabPanel">
                                    <UX
                                        id="claimanthome-weeklycertificationdatatable-tabb"
```
AFTER (ADA compliant):
```jsx
                    <UX type="row" className="mt-3 pl-2">
                        <UX
                            type="header"
                            id="weekCert"
                            size="2"
                            labelKey="weeklycertificationslbl"></UX>
                    </UX>
                    <UX type="row" className="col-md-8  mt-6">
                            <UX
                            type="para"
                            labelKey="weeklycertificationtooltiplbl"></UX>
                        </UX>
                    <UX type="row" className="pl-2">
                        <UX type="column" className="col-xl-12 col-lg-12 col-md-12 col-12 pl-0">
                            <UX id="tabbed_section_1" type="tabbedSection">
                                <UX tabTitleKey="all" type="tabPanel">
                                    <UX
                                        id="claimanthome-weeklycertificationdatatable-tabb"
```

---

## ADA FIX (tabPanel) from app/src/Pages/Benefits/ClaimantHome/#Index.root.jsx
BEFORE:
```jsx
                                <UX tabTitle="Not Started" type="tabPanel">
                                    <UX
                                        col-data-keys="rqstWkDt,pmtStatusDesc"
                                        col-header-keys="certificationweeklbl,statuslbl"
                                        datacollection="pendWeek"
                                        emptymsg-key="Empty_message"
                                        hover={false}
                                        keyfield="$id"
                                        customContent={{
                                            certificationweeklbl: CertificationWeek,
                                            statuslbl: formattedStatus,
                                        }}
```
AFTER (ADA compliant):
```jsx
                                <UX tabTitle="Not Started" type="tabPanel">
                                    <UX
                                        col-data-keys="rqstWkDt,pmtStatusDesc"
                                        col-header-keys="certificationweeklbl,statuslbl"
                                        datacollection="pendWeek"
                                        emptymsg-key="Empty_message"
                                        ariaLabelText={Util.getLabelValue('weeklycertificationslbl') + " " + Util.getLabelValue('status')}
                                        hover={false}
                                        keyfield="$id"
                                        customContent={{
                                            certificationweeklbl: CertificationWeek,
                                            statuslbl: formattedStatus,
                                        }}
```