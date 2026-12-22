# ADA examples for Lift <UX type="listItem">

---

## ADA FIX (listItem) from app/src/Pages/PUA/PUAWageInformation/#Index.root.jsx
BEFORE:
```jsx
                                <UX type="listItem">
                                    <UX type="section" sectionType="span" labelKey="ListItemLblTwo" id="listofacceptedtaxdocumentstooltip"></UX>
                                    <UX
                                        linkWith="listofacceptedtaxdocumentstooltip"
                                        position="top"
                                        type="tooltip"
                                        ariaLabel={Util.getLabelValue('ListItemLblTwo') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('listofacceptedtaxdocumentstooltip')}
                                        tooltipIcon="fa fa-info-circle remove-background-color"
                                        tooltipContent={
                                            <div>
                                                <p>{Util.getLabelValue('infotabparaone')}</p>
                                                <p class="m-0 p-0">{Util.getLabelValue('infotabparatwopartone')}</p>
                                                <p class="m-0 p-0">{Util.getLabelValue('infotabparatwoparttwo')}</p>
```
AFTER (ADA compliant):
```jsx
                                <UX type="listItem">
                                    <UX type="section" sectionType="span" labelKey="ListItemLblTwo" id="listofacceptedtaxdocumentstooltip"></UX>
                                    <UX
                                        linkWith="listofacceptedtaxdocumentstooltip"
                                        position="top"
                                        type="tooltip"
                                        ariaLabel={Util.getLabelValue('income') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('listofacceptedtaxdocumentstooltip')}
                                        tooltipIcon="fa fa-info-circle remove-background-color"
                                        tooltipContent={
                                            <div>
                                                <p>{Util.getLabelValue('infotabparaone')}</p>
                                                <p class="m-0 p-0">{Util.getLabelValue('infotabparatwopartone')}</p>
                                                <p class="m-0 p-0">{Util.getLabelValue('infotabparatwoparttwo')}</p>
```

---

## ADA FIX (listItem) from app/src/Pages/PUA/PUAWageInformation/#Index.root.jsx
BEFORE:
```jsx
                                <UX type="listItem">
                                    <UX type="section" sectionType="span" labelKey="ListItemLblTwo" id="listofacceptedtaxdocumentstooltip"></UX>
                                    <UX
                                        linkWith="listofacceptedtaxdocumentstooltip"
                                        position="top"
                                        type="tooltip"
                                        ariaLabel={Util.getLabelValue('ListItemLblTwo') + ' ' + Util.getLabelValue('tooltip')}
                                        tooltipIcon="fa fa-info-circle remove-background-color"
                                        tooltipContent={
                                            <div>
                                                <p>{Util.getLabelValue('infotabparaone')}</p>
                                                <p class="m-0 p-0">{Util.getLabelValue('infotabparatwopartone')}</p>
                                                <p class="m-0 p-0">{Util.getLabelValue('infotabparatwoparttwo')}</p>
```
AFTER (ADA compliant):
```jsx
                                <UX type="listItem">
                                    <UX type="section" sectionType="span" labelKey="ListItemLblTwo" id="listofacceptedtaxdocumentstooltip"></UX>
                                    <UX
                                        linkWith="listofacceptedtaxdocumentstooltip"
                                        position="top"
                                        type="tooltip"
                                        ariaLabel={Util.getLabelValue('ListItemLblTwo') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('listofacceptedtaxdocumentstooltip')}
                                        tooltipIcon="fa fa-info-circle remove-background-color"
                                        tooltipContent={
                                            <div>
                                                <p>{Util.getLabelValue('infotabparaone')}</p>
                                                <p class="m-0 p-0">{Util.getLabelValue('infotabparatwopartone')}</p>
                                                <p class="m-0 p-0">{Util.getLabelValue('infotabparatwoparttwo')}</p>
```