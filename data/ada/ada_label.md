# ADA examples for Lift <UX type="label">

---

## ADA FIX (label) from app/src/Pages/Revenue/WOTC/SearchEmployer/#Index.root.jsx
BEFORE:
```jsx
                    </UX>
                    <UX
                        type="page"
                        showIf={
                            AppContext.model.getValue('shownoresults')
                        }>
                            <span role="alert" aria-live="polite">
                        <UX
                            id="norecord"
                            type="label"
                            labelKey="norecordFound"
                            className="pl-0 pl-1 mt-3"></UX></span>
                    </UX>
                </UX>
            </UX>
        </UX>
    );
});
```
AFTER (ADA compliant):
```jsx
                    </UX>
                    <UX
                        type="page"
                        showIf={
                            AppContext.model.getValue('shownoresults')
                        }>
                        <span role="alert" aria-live="polite">
                            <UX
                                id="norecord"
                                type="label"
                                labelKey="norecordFound"
                                className="pl-0 pl-1 mt-3"></UX></span>
                    </UX>
                </UX>
            </UX>
        </UX>
    );
});
```

---

## ADA FIX (label) from app/src/Pages/ViewAndMaintain/PersonalInformation/RequestForUpdateChange/WorkflowResolution/Index.jsx
BEFORE:
```jsx
                    </UX>
                    <UX type="row">
                        <UX
                            type="label"
                            labelKey="requesttype"
                            className="m-0 p-2 col-12 col-sm-6 text-left pt-2 kv-label"></UX>
                        <ul className="list-unstyled m-0 p-2 pl-1 col-12 col-sm-6" role="list"
                            aria-label={Util.getLabelValue('requesttype')}>
                            {AppContext.model
                                .getValue('rqstUpdateChangeRsns')
                                ?.map((rqstUpdateChangeRsn) => {
                                    const isSelected =
                                        AppContext.model.getValue(
```
AFTER (ADA compliant):
```jsx
                    </UX>
                    <UX type="row">
                        <UX
                            type="label"
                            labelKey="requesttype"
                            className="m-0 p-2 col-12 col-sm-6 text-left pt-2 kv-label"></UX>
                        <ul className="list-unstyled m-0 p-2 pl-1 col-12 col-sm-6"
                            aria-label={Util.getLabelValue('requesttype')}>
                            {AppContext.model
                                .getValue('rqstUpdateChangeRsns')
                                ?.map((rqstUpdateChangeRsn) => {
                                    const isSelected =
                                        AppContext.model.getValue(
```

---

## ADA FIX (label) from app/src/Pages/Appeal/ScheduleStaffCalender/#index.root.jsx
BEFORE:
```jsx
            return targetDate.getDate();
        } catch {
            return '';
        }
    };

    // Helper: Get unavailability message if needed
    const getUnavailabilityText = (value) => {
        if (value === 'U') return 'Unavailable';
        if (value === 'R') return 'Restricted';
        if (value === 'A') return 'Approved';
        return '';
    };

   
    const buildCheckboxLabel = (dayName, dayOfWeek, time, value) => {
        const date = getDateForDayOfWeek(dayOfWeek);
        const dateStr = date ? ` ${date}` : '';
        const unavailable = getUnavailabilityText(value);
        return `${dayName}${dateStr} ${time}${unavailable ? ' ' + unavailable : ''}`.trim();
    };


    const buildHearingLinkLabel = (dayName, dayOfWeek, time, value) => {
        const date = getDateForDayOfWeek(dayOfWeek);
        const dateStr = date ? ` ${date}` : '';
        return `${dayName}${dateStr} ${time} ${value}`.trim();
    };

```
AFTER (ADA compliant):
```jsx
            return targetDate.getDate();
        } catch {
            return '';
        }
    };

    const getUnavailabilityText = (value) => {
        if (value === 'U') return 'Unavailable';
        if (value === 'R') return 'Restricted';
        if (value === 'A') return 'Approved';
        return '';
    };

   
    const buildCheckboxLabel = (dayName, dayOfWeek, time, value, isDisabled = false) => {
        const date = getDateForDayOfWeek(dayOfWeek);
        const dateStr = date ? ` ${date}` : '';
        const unavailable = isDisabled && value === 'U' ? '' : getUnavailabilityText(value);
        return `${dayName}${dateStr} ${time}${unavailable ? ' ' + unavailable : ''}`.trim();
    };


    const renderStatusLabel = (value, checkboxId, isDisabled = false) => {
        const statusText = getUnavailabilityText(value);
        if (!statusText) return null;
        const redundantWithDisabledState = isDisabled && value === 'U';
        return (
            <UX
                type="label"
                id={`statuslbl_${checkboxId}`}
                className="ml-1 mb-0 status-cell-label"
                aria-hidden={redundantWithDisabledState ? 'true' : undefined}>
                {statusText}
            </UX>
        );
    };


    const buildHearingLinkLabel = (dayName, dayOfWeek, time, value) => {
        const date = getDateForDayOfWeek(dayOfWeek);
        const dateStr = date ? ` ${date}` : '';
        return `${dayName}${dateStr} ${time} ${value}`.trim();
    };

```

---

## ADA FIX (label) from app/src/Pages/CrossMatches/WageDetailCrossMatch/#Index.root.jsx
BEFORE:
```jsx
            options: {
                disablePageTitle: true,
                showTotal: true,
                paginationTotalRenderer: (from, to, size) => {
                    if (size === 0) {
                        return (
                            <span aria-live="polite">
                                <UX
                                    type="label"
                                    labelKey="norecordfound"
                                    className="sr-only"
                                />
                                <span className="pagination-total" aria-hidden="true">
```
AFTER (ADA compliant):
```jsx
            options: {
                disablePageTitle: true,
                showTotal: true,
                paginationTotalRenderer: (from, to, size) => {
                    if (size === 0) {
                        return (
                            <span aria-live="polite" >
                                <UX
                                    type="label"
                                    labelKey="norecordfound"
                                    className="sr-only"
                                />
                                <span className="pagination-total" aria-hidden="true">
```

---

## ADA FIX (label) from app/src/Pages/Advocacy/AdvocacyInvoiceClosed/Index.jsx
BEFORE:
```jsx
                                </UX>
                            </UX>
                        </UX>
                        <UX type="row" className="pl-0">
                            <UX
                                type="column"
                                className="pl-0 col-md-6 col-lg-6 col-sm-12 ux-col-xs12">
                                <UX type="label" className="display-contents" labelKey="test"></UX>
                                <UX type="section" className="mt-2" sectionType="span"></UX>
                            </UX>

                            <UX
                                type="column"
                                className="pl-0 col-md-6 col-lg-6 col-sm-12 ux-col-xs12">
                                <UX
```
AFTER (ADA compliant):
```jsx
                                </UX>
                            </UX>
                        </UX>
                        <UX type="row" className="pl-0">
                            <UX
                                type="column"
                                className="pl-0 col-md-6 col-lg-6 col-sm-12 ux-col-xs12"
                                aria-hidden="true">
                            </UX>

                            <UX
                                type="column"
                                className="pl-0 col-md-6 col-lg-6 col-sm-12 ux-col-xs12">
                                <UX
```

---

## ADA FIX (label) from app/src/Pages/DUA/InitialQuestions/#index.root.jsx
BEFORE:
```jsx
                        <UX labelKey="countriesaffect" className="addrequiredasterisk" type="label" />
                        <span aria-live="polite" aria-atomic="true" className="sr-only">{announcement}</span>
                        <UX type="column" className="col-md-12 mb-2">
                            <UX type="para" className="mb-1" labelKey="filterCountyName" />
                            <UX type="row" className="d-flex align-items-center">
                                <UX
                                    type="text"
                                    labelKey="countriesaffect"
                                    ariaLabelText={Util.getLabelValue('countriesaffect') + ' ' + Util.getLabelValue('filterCountyName')}
                                    className="col-md-5 hideCustomLabel mr-3"
                                    placeholder={Util.getLabelValue('typeCountyName')}
                                    model="countyFilterText"
                                    change={(e) => setFilterText(e.target.value)}
                                />
                                <UX
```
AFTER (ADA compliant):
```jsx
                        <UX labelKey="countriesaffect" className="addrequiredasterisk" type="label" />
                        <span aria-live="polite" aria-atomic="true" className="sr-only">{announcement}</span>
                        <UX type="column" className="col-md-12 mb-2">
                            <UX type="para" className="mb-1" labelKey="filterCountyName" />
                            <UX type="row" className="d-flex align-items-center">
                                <UX
                                    id="countyFilterTextId"
                                    type="text"
                                    labelKey="countriesaffect"
                                    className="col-md-5 hideCustomLabel mr-3"
                                    placeholder={Util.getLabelValue('typeCountyName')}
                                    model="countyFilterText"
                                    change={(e) => setFilterText(e.target.value)}
                                />
                                <UX
```

---

## ADA FIX (label) from app/src/Pages/DUA/InitialQuestions/#index.root.jsx
BEFORE:
```jsx
                                        </div>
                                    );
                                });
                            })()}
                        </UX>
                        <UX type="row" showIf={Boolean(AppContext.model.getValue('countyCheck'))}>
                            <span
                                style={{ color: 'red', fontWeight: 'bold', marginRight: 3, marginTop: 3 }}
                                aria-label="error" className="fa fa-warning" aria-hidden="true"
                            ></span>
                            <span className='sr-only'>error</span>
                            <UX
                                id="fieldError"
                                symbol="error"
                                type="fieldError"
                                labelKey="selectOneCounty"
                            />
                        </UX>
                    </UX>
                    <UX
                        labelKey="UnempRsnlbl"
                        rows="2"
                        type="textarea"
```
AFTER (ADA compliant):
```jsx
                                        </div>
                                    );
                                });
                            })()}
                        </UX>
                        <UX type="row" showIf={Boolean(AppContext.model.getValue('countyCheck'))}>
                            <span role="alert" aria-live="assertive" className="d-flex align-items-center">
                                <span
                                    style={{ color: 'red', fontWeight: 'bold', marginRight: 3 }}
                                    className="fa fa-warning" aria-hidden="true"
                                ></span>
                                <span className="sr-only">error</span>
                                <UX
                                    className="ux-error-msg ux-text-danger ml-0"
                                    id="fieldError"
                                    type="label"
                                    labelKey="selectOneCounty"></UX>
                            </span>
                        </UX>
                    </UX>
                    <UX
                        labelKey="UnempRsnlbl"
                        rows="2"
                        type="textarea"
```

---

## ADA FIX (label) from app/src/Pages/UCFE/#index.root.jsx
BEFORE:
```jsx
                            id="dutyStationLiveRegion"
                            role="alert"
                            aria-live="assertive"
                            aria-atomic="true"
                            className="sr-announce-only">
                        </span>
                        <div
                            className="checkboxerror">
                            {dutyStationError
                                ? <><span className="fa fa-warning" aria-hidden="true"></span>{' '}{getValidationMessage('dutystation')}</>
                                : ''}
                        </div>
                        <UX
                            type="label"
                            className="textDanger"
                            labelKey="dutyStnStateCDExlbl"
                            showIf={getCustomExceptionContent('DutyStnStateCD')}
                        ></UX>
                    </UX>
                </UX>
                <UX type="row" className="info-field-row mt-3">
                    <UX type="column" className="col-3 info-label-column">
                        <UX type="label" className="kv-label" labelKey="dateofsep"></UX>
                    </UX>
                    <UX type="column" className="col-3 info-value-column">
                        <UX type="label" className="sr-only" labelKey="dateofsep"></UX>
```
AFTER (ADA compliant):
```jsx
                            id="dutyStationLiveRegion"
                            role="alert"
                            aria-live="assertive"
                            aria-atomic="true"
                            className="sr-announce-only">
                        </span>
                        <UX
                            type="label"
                            className="textDanger"
                            labelKey="dutyStnStateCDExlbl"
                            showIf={getCustomExceptionContent('DutyStnStateCD')}
                        ></UX>
                    </UX>
                </UX>

                <UX type="row" className="info-field-row mt-3">
                    <UX type="column" className="col-3 info-label-column">
                        <UX type="label" className="kv-label" labelKey="dateofsep"></UX>
                    </UX>
                    <UX type="column" className="col-3 info-value-column">
                        <UX type="label" className="sr-only" labelKey="dateofsep"></UX>
```

---

## ADA FIX (label) from app/src/Pages/Appeal/ScheduleStaffCalender/#index.root.jsx
BEFORE:
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.monday}
                </UX>
            );
        } else if (rowData.rowNumber === '40') {
            // Select All row
            const selectAllLabel = buildSelectAllCheckboxLabel('Monday', 1, rowData.monday);
            return (
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                    <UX type="column" className="col-md-2 pl-0">
                        <UX
                            id={`selectmonday_${rowData.$id}`}
                            type="checkbox"
                            trueValue="Y"
                            falseValue="N"
                            ariaLabelText={selectAllLabel}
                            onChange={() => {
                                const checkboxId = `selectmonday_${rowData.$id}`;
                                selectAll(1, rowData);
                                setTimeout(() => {
                                    const checkbox = document.getElementById(checkboxId);
                                    if (checkbox) checkbox.focus();
                                }, 0);
                            }}
                            disabled={rowData.monday === 'H' ? true : false}
                            model={`scheduleCalenderList[${index}].monday`}></UX>
                    </UX>
                    <UX type="column" className="col-md-10 pl-0">
                        <UX
                            type="label"
                            labelKey="S"></UX>
                    </UX>
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```
AFTER (ADA compliant):
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.monday}
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```

---

## ADA FIX (label) from app/src/Pages/Appeal/ScheduleStaffCalender/#index.root.jsx
BEFORE:
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.tuesday}
                </UX>
            );
        } else if (rowData.rowNumber === '40') {
            // Select All row
            const selectAllLabel = buildSelectAllCheckboxLabel('Tuesday', 2, rowData.tuesday);
            return (
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                    <UX type="column" className="col-md-2 pl-0">
                        <UX
                            id={`selecttuesday_${rowData.$id}`}
                            type="checkbox"
                            ariaLabelText={selectAllLabel}
                            trueValue="Y"
                            falseValue="N"
                            onChange={() => {
                                const checkboxId = `selecttuesday_${rowData.$id}`;
                                selectAll(2, rowData);
                                setTimeout(() => {
                                    const checkbox = document.getElementById(checkboxId);
                                    if (checkbox) checkbox.focus();
                                }, 0);
                            }}
                            disabled={rowData.tuesday === 'H' ? true : false}
                            model={`scheduleCalenderList[${index}].tuesday`}></UX>
                    </UX>
                    <UX type="column" className="col-md-10 pl-0">
                        <UX
                            type="label"
                            labelKey="S"></UX>
                    </UX>
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```
AFTER (ADA compliant):
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.tuesday}
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```

---

## ADA FIX (label) from app/src/Pages/Appeal/ScheduleStaffCalender/#index.root.jsx
BEFORE:
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.friday}
                </UX>
            );
        } else if (rowData.rowNumber === '40') {
            // Select All row
            const selectAllLabel = buildSelectAllCheckboxLabel('Friday', 5, rowData.friday);
            return (
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                    <UX type="column" className="col-md-2 pl-0">
                        <UX
                            id={`selectfriday_${rowData.$id}`}
                            type="checkbox"
                            ariaLabelText={selectAllLabel}
                            trueValue="Y"
                            falseValue="N"
                            onChange={() => {
                                const checkboxId = `selectfriday_${rowData.$id}`;
                                selectAll(5, rowData);
                                setTimeout(() => {
                                    const checkbox = document.getElementById(checkboxId);
                                    if (checkbox) checkbox.focus();
                                }, 0);
                            }}
                            disabled={rowData.friday === 'H' ? true : false}
                            model={`scheduleCalenderList[${index}].friday`}></UX>
                    </UX>
                    <UX type="column" className="col-md-10 pl-0">
                        <UX
                            type="label"
                            labelKey="S"></UX>
                    </UX>
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```
AFTER (ADA compliant):
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.friday}
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```

---

## ADA FIX (label) from app/src/Pages/AppealReqInfo/#index.root.jsx
BEFORE:
```jsx
        }
    };

    const dataTableComplete = {
        pagination: {
            options: {
                disablePageTitle: true,
                hideSizePerPage: true,
                hidePageListOnlyOnePage: false,
                sizePerPageRenderer: sizePerPageRenderer,
                pageListRenderer: pageListRenderer,
                paginationTotalRenderer: (from, to, size) => (
                    <span className="pagination-total" aria-live="polite">
                        <UX
                            type="label"
                            labelKey="datatablePaginationContent"
                            labelSubstituteText={{ from, to, size }}
                        />
                    </span>
                ),
            },
        },
    };
    const viewFileTemplate = (col, row, index) => {
        return (
```
AFTER (ADA compliant):
```jsx
        }
    };

    const dataTableComplete = {
        pagination: {
            options: {
                hideSizePerPage: false,
                hidePageListOnlyOnePage: false,
                sizePerPageRenderer: sizePerPageRenderer,
                pageListRenderer: pageListRenderer,
                disablePageTitle: true,
                showTotal: true,
                paginationTotalRenderer: (from, to, size) => (
                    <UX
                        type="label"
                        className="pagination-content"
                        labelKey="datatablePaginationContent"
                        labelSubstituteText={{
                            from: from,
                            to: to,
                            size: size
                        }}
                    >
                    </UX>
                ),
            },
        },
    };
    const viewFileTemplate = (col, row, index) => {
        return (
```

---

## ADA FIX (label) from app/src/Pages/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/EarningsinExcess/Index.jsx
BEFORE:
```jsx
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="bspdemprlbl"
                                    labelKey="bspdemprlbl"
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.bspdEmprIn"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-md-6 mt-3">
                                <UX id="contemprlbltxt" className="bold-text" type="label" labelKey="contemprlbl" />
```
AFTER (ADA compliant):
```jsx
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="bspdemprlbl"
                                    labelKey="bspdemprlbl"
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    ariaLabelText={Util.getLabelValue('bspdemprlbl')}
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.bspdEmprIn"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-md-6 mt-3">
                                <UX id="contemprlbltxt" className="bold-text" type="label" labelKey="contemprlbl" />
```

---

## ADA FIX (label) from app/src/Pages/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/EarningsinExcess/Index.jsx
BEFORE:
```jsx
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="contemprlbl"
                                    labelKey="contemprlbl"
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.contEmprIn"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-md-6 mt-3">
                                <UX id="nbaexistslbltxt" className="bold-text" type="label" labelKey="nbaexistslbl" />
```
AFTER (ADA compliant):
```jsx
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="contemprlbl"
                                    labelKey="contemprlbl"
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    ariaLabelText={Util.getLabelValue('contemprlbl')}
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.contEmprIn"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-md-6 mt-3">
                                <UX id="nbaexistslbltxt" className="bold-text" type="label" labelKey="nbaexistslbl" />
```

---

## ADA FIX (label) from app/src/Pages/EligiblityMonetaryIssues/IssueDetails/MailingDetails/#index.root.jsx
BEFORE:
```jsx
                                    <UX type="para" labelKey="requiredinstructionaltext"></UX>
                                </UX>
                            </UX>

                        </UX>
                        <UX type="row" className="col-md-12 checkBoxGroupTextAlign pl-0">
                            <UX
                                id="determinationGrp"
                                ariaLabelText="checkbox"
                                type="section"
                                sectionType="div"
                                className="checkBoxGroupTextAlign">
                                <UX
                                    id="clmtBox"
                                    labelKey="claimant"
```
AFTER (ADA compliant):
```jsx
                                    <UX type="para" labelKey="requiredinstructionaltext"></UX>
                                </UX>
                            </UX>

                        </UX>
                        <UX type="row" className="col-md-12 checkBoxGroupTextAlign pl-0">
                            <UX type="label" className="font-weight-bold mb-2 ux-col-12 pl-0">
                                {Util.getLabelValue('choosereceipentslbl')}
                            </UX>
                            <UX
                                id="determinationGrp"
                                ariaLabelText={Util.getLabelValue('choosereceipentslbl')}
                                type="section"
                                sectionType="div"
                                className="checkBoxGroupTextAlign">
                                <UX
                                    id="clmtBox"
                                    labelKey="claimant"
```

---

## ADA FIX (label) from app/src/Pages/Extensions/EmploymentDetails/JobTitleSearchModal/Index.jsx
BEFORE:
```jsx

const occupationpagination = {
    pagination: {
        options: {
            disablePageTitle: true,
            showTotal: true,
            paginationTotalRenderer: (from, to, size) => (
                <UX
                    type="label"
                    className="pagination-content"
                    labelKey="datatablePaginationContent"
                    labelSubstituteText={{
                        from: from,
                        to: to,
                        size: size
                    }}
                >
                </UX>
            ),
            hideSizePerPage: true,
            hidePageListOnlyOnePage: true,
            pageButtonRenderer: pageButtonRenderer,
            pageListRenderer: pageListRenderer,
            sizePerPageRenderer: sizePerPageRenderer,
        },
    },
};

```
AFTER (ADA compliant):
```jsx

const occupationpagination = {
    pagination: {
        options: {
            disablePageTitle: true,
            showTotal: true,
            paginationTotalRenderer: (from, to, size) => {
                if (size === 0) {
                    return (
                        <span aria-live="polite" >
                            <UX
                                type="label"
                                labelKey="norecordfound"
                                className="sr-only"
                            />
                            <span className="pagination-total" aria-hidden="true">
                                <UX
                                    type="label"
                                    labelKey="datatablePaginationContent"
                                    labelSubstituteText={{ from, to, size }}
                                />
                            </span>
                        </span>
                    );
                }
                return (
                    <span className="pagination-total" aria-live="polite">
                        <UX
                            type="label"
                            labelKey="datatablePaginationContent"
                            labelSubstituteText={{ from, to, size }}
                        />
                    </span>
                );
            },
            hideSizePerPage: true,
            hidePageListOnlyOnePage: true,
            pageListRenderer: pageListRenderer,
            sizePerPageRenderer: sizePerPageRenderer,
        },
    },
};

```

---

## ADA FIX (label) from app/src/Pages/Appeal/ScheduleStaffCalender/#index.root.jsx
BEFORE:
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.monday}
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```
AFTER (ADA compliant):
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.monday}
                </UX>
            );
        } else if (rowData.rowNumber === '40') {
            // Select All row
            const selectAllLabel = buildSelectAllCheckboxLabel('Monday', 1, rowData.monday);
            return (
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                    <UX type="column" className="col-md-2 pl-0">
                        <UX
                            id={`selectmonday_${rowData.$id}`}
                            type="checkbox"
                            trueValue="Y"
                            falseValue="N"
                            ariaLabelText={selectAllLabel}
                            onChange={() => {
                                const checkboxId = `selectmonday_${rowData.$id}`;
                                selectAll(1, rowData);
                                setTimeout(() => {
                                    const checkbox = document.getElementById(checkboxId);
                                    if (checkbox) checkbox.focus();
                                }, 0);
                            }}
                            disabled={rowData.monday === 'H' ? true : false}
                            model={`scheduleCalenderList[${index}].monday`}></UX>
                    </UX>
                    <UX type="column" className="col-md-10 pl-0">
                        <UX
                            type="label"
                            labelKey="S"></UX>
                    </UX>
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```

---

## ADA FIX (label) from app/src/Pages/Appeal/ScheduleStaffCalender/#index.root.jsx
BEFORE:
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.tuesday}
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```
AFTER (ADA compliant):
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.tuesday}
                </UX>
            );
        } else if (rowData.rowNumber === '40') {
            // Select All row
            const selectAllLabel = buildSelectAllCheckboxLabel('Tuesday', 2, rowData.tuesday);
            return (
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                    <UX type="column" className="col-md-2 pl-0">
                        <UX
                            id={`selecttuesday_${rowData.$id}`}
                            type="checkbox"
                            ariaLabelText={selectAllLabel}
                            trueValue="Y"
                            falseValue="N"
                            onChange={() => {
                                const checkboxId = `selecttuesday_${rowData.$id}`;
                                selectAll(2, rowData);
                                setTimeout(() => {
                                    const checkbox = document.getElementById(checkboxId);
                                    if (checkbox) checkbox.focus();
                                }, 0);
                            }}
                            disabled={rowData.tuesday === 'H' ? true : false}
                            model={`scheduleCalenderList[${index}].tuesday`}></UX>
                    </UX>
                    <UX type="column" className="col-md-10 pl-0">
                        <UX
                            type="label"
                            labelKey="S"></UX>
                    </UX>
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```

---

## ADA FIX (label) from app/src/Pages/Appeal/ScheduleStaffCalender/#index.root.jsx
BEFORE:
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.friday}
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```
AFTER (ADA compliant):
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.friday}
                </UX>
            );
        } else if (rowData.rowNumber === '40') {
            // Select All row
            const selectAllLabel = buildSelectAllCheckboxLabel('Friday', 5, rowData.friday);
            return (
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                    <UX type="column" className="col-md-2 pl-0">
                        <UX
                            id={`selectfriday_${rowData.$id}`}
                            type="checkbox"
                            ariaLabelText={selectAllLabel}
                            trueValue="Y"
                            falseValue="N"
                            onChange={() => {
                                const checkboxId = `selectfriday_${rowData.$id}`;
                                selectAll(5, rowData);
                                setTimeout(() => {
                                    const checkbox = document.getElementById(checkboxId);
                                    if (checkbox) checkbox.focus();
                                }, 0);
                            }}
                            disabled={rowData.friday === 'H' ? true : false}
                            model={`scheduleCalenderList[${index}].friday`}></UX>
                    </UX>
                    <UX type="column" className="col-md-10 pl-0">
                        <UX
                            type="label"
                            labelKey="S"></UX>
                    </UX>
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```

---

## ADA FIX (label) from app/src/Pages/Extensions/EmploymentDetails/OutOfStateEmploymentDetails/#Index.root.jsx
BEFORE:
```jsx
                        showIf={!AppContext.model.getValue('CollectEmprInfo.ShowIssueComponent')}>
                        <UX type="row">
                            <UX type="header" header-size="2" labelKey="StateWhereWorked" className="dtmb-section-heading"></UX>
                        </UX>
                        <UX type="row">
                            <UX type="row" className="pl-0 d-flex pt-0 search-row">
                                <p className="sr-only" id="opensamodalid" aria-hidden="true">
                                    {Util.getLabelValue('opensamodal')}
                                </p>
                                <UX
                                    type="label"
                                    className="pt-1"
                                    required
                                    labelKey="areaofwork"
                                    labelSubstituteText={labelErrors.translate('areaofwork')}
```
AFTER (ADA compliant):
```jsx
                        showIf={!AppContext.model.getValue('CollectEmprInfo.ShowIssueComponent')}>
                        <UX type="row">
                            <UX type="header" header-size="2" labelKey="StateWhereWorked" className="dtmb-section-heading"></UX>
                        </UX>
                        <UX type="row">
                            <UX type="row" className="pl-0 d-flex pt-0 search-row">
                                <UX
                                    type="label"
                                    className="pt-1"
                                    required
                                    labelKey="areaofwork"
                                    labelSubstituteText={labelErrors.translate('areaofwork')}
```

---

## ADA FIX (label) from app/src/Pages/Bam/QCAuditLog/Index.jsx
BEFORE:
```jsx
        pagination: {
            options: {
                disablePageTitle: true,
                showTotal: true,
                sizePerPageRenderer: sizePerPageRenderer,
                pageListRenderer: pageListRenderer,
                paginationTotalRenderer: (from, to, size) => (
                    <span className="pagination-total" aria-live="polite">
                        <UX
                            type="label"
                            className="pagination-content"
                            labelKey="datatablePaginationContent"
                            labelSubstituteText={{
```
AFTER (ADA compliant):
```jsx
        pagination: {
            options: {
                disablePageTitle: true,
                showTotal: true,
                sizePerPageRenderer: sizePerPageRenderer,
                pageListRenderer: pageListRenderer,
                paginationTotalRenderer: (from, to, size) => size === 0 ? (
                    <span className="pagination-total" aria-live="polite">
                        <UX
                            type="label"
                            className="pagination-content"
                            role="alert"
                            ariaLive="assertive"
                            labelKey="Empty_message"
                        ></UX>
                    </span>
                ) : (
                    <span className="pagination-total" aria-live="polite">
                        <UX
                            type="label"
                            className="pagination-content"
                            labelKey="datatablePaginationContent"
                            labelSubstituteText={{
```

---

## ADA FIX (label) from app/src/Pages/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/EarningsinExcess/Index.jsx
BEFORE:
```jsx
                                <UX id="contemprlbltxt" className="bold-text" type="label" labelKey="contemprlbl" />
                            </UX>
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="contemprlbl"
                                    labelKey="contemprlbl"
                                    ariaLabelText={Util.getLabelValue('contemprlbl')}
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.contEmprIn"></UX>
                            </UX>
```
AFTER (ADA compliant):
```jsx
                                <UX id="contemprlbltxt" className="bold-text" type="label" labelKey="contemprlbl" />
                            </UX>
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="contemprlbl"
                                    labelKey="contemprlbl"
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.contEmprIn"></UX>
                            </UX>
```

---

## ADA FIX (label) from app/src/Pages/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/EarningsinExcess/Index.jsx
BEFORE:
```jsx
                                <UX id="nbaexistslbltxt" className="bold-text" type="label" labelKey="nbaexistslbl" />
                            </UX>
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="nbaexistslbl"
                                    labelKey="nbaexistslbl"
                                    ariaLabelText={Util.getLabelValue('nbaexistslbl')}
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.nbaExistIn"></UX>
                            </UX>
```
AFTER (ADA compliant):
```jsx
                                <UX id="nbaexistslbltxt" className="bold-text" type="label" labelKey="nbaexistslbl" />
                            </UX>
                            <UX type="column" className="col-12 col-sm-6 text-left">
                                <UX
                                    id="nbaexistslbl"
                                    labelKey="nbaexistslbl"
                                    className="radio-group-horizontal hideCustomLabel"
                                    type="radioGroup"
                                    vertical-align="false"
                                    ref-table="YESNO"
                                    model="earnings.nbaExistIn"></UX>
                            </UX>
```

---

## ADA FIX (label) from app/src/Pages/ModifyWorksharePlan/#index.root.jsx
BEFORE:
```jsx
                            change={onChangeterminate}>
                            <UX id="terminatelbl_1" type="radioButton" value="Y" labelKey="yeslbl" />
                            <UX id="terminatelbl_2" type="radioButton" value="N" labelKey="nolbl" />
                        </UX>
                    </UX>
                    <UX type="row">
                        <UX
                            type="label"
                            labelKey={
                                AppContext.model.getValue('wrkshrupdate.terminate') === appConstants.yes
                                    ? 'reqterminatedatelbl'
                                    : 'terminatedatelbl'
                            }
                            className="col-12 col-sm-6 text-right kv-label"></UX>

                        <UX
                            type="date"
                            labelKey={
                                AppContext.model.getValue('wrkshrupdate.terminate') === appConstants.yes
                                    ? 'reqterminatedatelbl'
                                    : 'terminatedatelbl'
```
AFTER (ADA compliant):
```jsx
                            change={onChangeterminate}>
                            <UX id="terminatelbl_1" type="radioButton" value="Y" labelKey="yeslbl" />
                            <UX id="terminatelbl_2" type="radioButton" value="N" labelKey="nolbl" />
                        </UX>
                    </UX>
                    <UX type="row">
                        <span
                            aria-hidden={AppContext.model.getValue('wrkshrupdate.terminate') === appConstants.yes ? 'true' : undefined}
                            className="col-12 col-sm-6 text-right bold-text">
                            <UX
                                type="label"
                                labelKey={
                                    AppContext.model.getValue('wrkshrupdate.terminate') === appConstants.yes
                                        ? 'reqterminatedatelbl'
                                        : 'terminatedatelbl'
                                }
                            />
                        </span>
                        <UX
                            type="date"
                            labelKey={
                                AppContext.model.getValue('wrkshrupdate.terminate') === appConstants.yes
                                    ? 'reqterminatedatelbl'
                                    : 'terminatedatelbl'
```

---

## ADA FIX (label) from app/src/Pages/CrossMatches/WageDetailCrossMatch/#Index.root.jsx
BEFORE:
```jsx
            options: {
                disablePageTitle: true,
                showTotal: true,
                paginationTotalRenderer: (from, to, size) => {
                    if (size === 0) {
                        return (
                            <span className="pagination-total" aria-hidden="true">
                                <UX
                                    type="label"
                                    labelKey="datatablePaginationContent"
                                    labelSubstituteText={{ from, to, size }}
                                />
                            </span>
                        );
                    }
                    return (
                        <span className="pagination-total" aria-live="polite">
                            <UX
```
AFTER (ADA compliant):
```jsx
            options: {
                disablePageTitle: true,
                showTotal: true,
                paginationTotalRenderer: (from, to, size) => {
                    if (size === 0) {
                        return (
                            <span aria-live="polite">
                                <UX
                                    type="label"
                                    labelKey="norecordfound"
                                    className="sr-only"
                                />
                                <span className="pagination-total" aria-hidden="true">
                                    <UX
                                        type="label"
                                        labelKey="datatablePaginationContent"
                                        labelSubstituteText={{ from, to, size }}
                                    />
                                </span>
                            </span>
                        );
                    }
                    return (
                        <span className="pagination-total" aria-live="polite">
                            <UX
```

---

## ADA FIX (label) from app/src/Pages/CancelDebt/CancelOrReversalConfirmation/#index.root.jsx
BEFORE:
```jsx
                            dataTableProps={amountSummaryDataTableProps}
                        />
                    </UX>
                </UX>
                <UX type="row" className="inline-label-layout col-sm-12 pt-3 pb-3 left">
                    <UX type="column" className="label-column col-sm-3 left pl-0">
                        <UX type="label" labelKey="comment" />
                    </UX>
                    <UX type="column" className="field-column ux-col-md-6">
                        <UX
                            columns="2"
                            control-size="6"
                            id="noresize"
                            maxLength="250"
                            showRemaining="false"
                            model="cancelConfirmationModel.comment"
                            type="textarea"
                            ariaLabelText={Util.getLabelValue('comment')}
                            readOnly
                            className="hideCustomLabel m-0 hideRequiredLabel"
                            wrapperClass="hideCustomLabel"
                            tabindex="-1"></UX>
                    </UX>
                </UX>
```
AFTER (ADA compliant):
```jsx
                            dataTableProps={amountSummaryDataTableProps}
                        />
                    </UX>
                </UX>
                <UX type="row" className="inline-label-layout col-sm-12 pt-3 pb-3 left">
                    <UX type="column" className="label-column col-sm-3 left pl-0">
                        <UX type="label" id="testcomment" className="kv-label" labelKey="comment" />
                    </UX>
                    <UX type="column" className="field-column ux-col-md-6">
                        <UX
                            columns="2"
                            control-size="6"
                            id="noresize"
                            maxLength="250"
                            showRemaining="false"
                            model="cancelConfirmationModel.comment"
                            type="textarea"
                            arialabel={Util.getLabelValue('comment')}
                            readOnly
                            className="hideCustomLabel m-0 hideRequiredLabel"
                            wrapperClass="hideCustomLabel"
                            tabindex="-1"></UX>
                    </UX>
                </UX>
```

---

## ADA FIX (label) from app/src/Pages/ViewAndMaintain/EmploymentDetails/AddEmployment/AddEmployment.jsx
BEFORE:
```jsx
                getCurrentDate(AppContext.model.getValue('emprSave.emptBeginDT')),
            );
        } else {
            return '01-01-0001';
        }
    };
    jobSearch = async () => {
        AppContext.model.setValue('ShowJobSearchGrid', false);
        if (
            this.validate({
                model: 'TitleSearch',
            }).isError
```
AFTER (ADA compliant):
```jsx
                getCurrentDate(AppContext.model.getValue('emprSave.emptBeginDT')),
            );
        } else {
            return '01-01-0001';
        }
    };
    dataTableCompleteEmphistory = {
        pagination: {
            options: {
                disablePageTitle: true,
                showTotal: true,
                pageListRenderer: pageListRenderer,
                sizePerPageRenderer: sizePerPageRenderer,
                paginationTotalRenderer: (from, to, size) => {
                    if (size === 0) {
                        return (
                            <span aria-live="polite" >
                                <UX
                                    type="label"
                                    labelKey="norecordfound"
                                    className="sr-only"
                                />
                                <span className="pagination-total" aria-hidden="true">
                                    <UX
                                        type="label"
                                        labelKey="datatablePaginationContent"
                                        labelSubstituteText={{ from, to, size }}
                                    />
                                </span>
                            </span>
                        );
                    }
                    return (
                        <span className="pagination-total" aria-live="polite">
                            <UX
                                type="label"
                                labelKey="datatablePaginationContent"
                                labelSubstituteText={{ from, to, size }}
                            />
                        </span>
                    );
                },
            },
        },
    }
    jobSearch = async () => {
        AppContext.model.setValue('ShowJobSearchGrid', false);
        if (
            this.validate({
                model: 'TitleSearch',
            }).isError
```

---

## ADA FIX (label) from app/src/Pages/Bam/SummaryOfInvestigation/#Index.root.jsx
BEFORE:
```jsx
    },
};

const acceptedFileExtension = () => {
    return '.bmp, .gif, .png, .jpg, .jpeg, .tif, .tiff, .pdf';
};

const getInvestigationSummary = async () => {
    AppContext.model.setValue('IsDirty', false);

    const summary = await ClaimsService.GetSummaryOfInvestigation({
        request: {
```
AFTER (ADA compliant):
```jsx
    },
};

const acceptedFileExtension = () => {
    return '.bmp, .gif, .png, .jpg, .jpeg, .tif, .tiff, .pdf';
};
const dataTableComplete = {
    pagination: {
        options: {
            disablePageTitle: true,
            showTotal: true,
            hideSizePerPage: false,
            hidePageListOnlyOnePage: false,
            pageListRenderer: pageListRenderer,
            sizePerPageRenderer: sizePerPageRenderer,
            pageButtonRenderer: pageButtonRenderer,
            paginationTotalRenderer: (from, to, size) => {
                if (size === 0) {
                    return (
                        <span aria-live="polite" >
                            <UX
                                type="label"
                                labelKey="norecordfound"
                                className="sr-only"
                            />
                            <span className="pagination-total" aria-hidden="true">
                                <UX
                                    type="label"
                                    labelKey="datatablePaginationContent"
                                    labelSubstituteText={{ from, to, size }}
                                />
                            </span>
                        </span>
                    );
                }
                return (
                    <span className="pagination-total" aria-live="polite">
                        <UX
                            type="label"
                            labelKey="datatablePaginationContent"
                            labelSubstituteText={{ from, to, size }}
                        />
                    </span>
                );
            },
        },
    },
};

const getInvestigationSummary = async () => {
    AppContext.model.setValue('IsDirty', false);

    const summary = await ClaimsService.GetSummaryOfInvestigation({
        request: {
```

---

## ADA FIX (label) from app/src/Pages/ClaimantCertification/RequestWeeklyBenefit/#index.root.jsx
BEFORE:
```jsx
                <>
                    <UX type="row" className="d-inline-block w-100 ">
                        <UX type="column" className="mb-0 pb-0">
                            <UX type="label" labelKey="pleasenotelbl" className="mb-0 pb-0"></UX>
                        </UX>
                        <div className="col-12 mb-0 pb-0">
                            <ul className="list-unstyled mb-0 pb-0" role="list" aria-label="pleasenotelbl">
                                <li className="mb-2" role="listitem" aria-level="1">
                                    <UX type="para" labelKey="para4lbl" className="d-inline mb-0 pb-0"></UX>
                                </li>


                                <li className="mb-2" role="listitem" aria-level="1">
                                    <UX type="para" labelKey="para5lbl" className="d-inline mb-0 pb-0"></UX>
                                </li>
                            </ul>
                        </div>
                        {/* <UX type="column" className="mb-0 pb-0">
                        <UX type="para" labelKey="para6lbl" className="mb-0 pb-0"></UX>
```
AFTER (ADA compliant):
```jsx
                <>
                    <UX type="row" className="d-inline-block w-100 ">
                        <UX type="column" className="mb-0 pb-0">
                            <UX type="label" labelKey="pleasenotelbl" className="mb-0 pb-0"></UX>
                        </UX>
                        <div className="col-12 mb-0 pb-0">
                            <ul className="list-unstyled mb-0 pb-0">
                                <li className="mb-2">
                                    <UX type="para" labelKey="para4lbl" className="d-inline mb-0 pb-0"></UX>
                                </li>


                                <li className="mb-2">
                                    <UX type="para" labelKey="para5lbl" className="d-inline mb-0 pb-0"></UX>
                                </li>
                            </ul>
                        </div>
                        {/* <UX type="column" className="mb-0 pb-0">
                        <UX type="para" labelKey="para6lbl" className="mb-0 pb-0"></UX>
```

---

## ADA FIX (label) from app/src/Pages/ViewAndMaintain/PaymentSummary/PaymentSummary.jsx
BEFORE:
```jsx
            return (
                row.paymentID ?
                    <UX
                        id={`viewReportingUnit_${row.$id}`}
                        type="hyperLink"
                        role="button"
                        arialabelledby={`paymentdetailsid_${row.$id}`}
                        className="editduapgm-link-color"
                        click={() => {
                            this.selectedRow(row);
                        }}>
                        <UX
                            className="sr-only"
                            type="label"
                            ariaLabel={Util.getLabelValue('PaymentDetails') + ' ' + appConstants.opensamodal}
                            labelKey="PaymentDetails"
                            id={`paymentdetailsid_${row.$id}`}></UX>

                        {row.paymentID}
                    </UX> : Util.getLabelValue('NotApplicable')
            );
    };

    effBgnDt = (index, row) => {
        if (row.effBeginDate !== null) {
```
AFTER (ADA compliant):
```jsx
            return (
                row.paymentID ?
                    <UX
                        id={`viewReportingUnit_${row.$id}`}
                        type="hyperLink"
                        role="button"
                        ariaLabel={row.paymentID + ' ' + Util.getLabelValue('PaymentDetails')}
                        className="editduapgm-link-color"
                        click={() => {
                            this.selectedRow(row);
                        }}
                    > {row.paymentID}
                    </UX> : Util.getLabelValue('NotApplicable')
            );
    };

    effBgnDt = (index, row) => {
        if (row.effBeginDate !== null) {
```

---

## ADA FIX (label) from app/src/Pages/Revenue/AccountMaintenance/MaintainLiability/QualificationDate/#Index.root.jsx
BEFORE:
```jsx
                                        type="label"></UX>
                                    <UX
                                        selector="#dumping"
                                        linkWith="EmpPaid1000"
                                        position="top"
                                        type="tooltip"
                                        tooltipIcon="fa fa-info-circle"
                                        labelKey="EmpPaid1000tooltiplbl"></UX>
                                </UX>
                                <UX type="column" className="col-md-6 p-0">
                                    <UX
                                        id="hasEmpPaid"
```
AFTER (ADA compliant):
```jsx
                                        type="label"></UX>
                                    <UX
                                        selector="#dumping"
                                        linkWith="EmpPaid1000"
                                        position="top"
                                        type="tooltip"
                                        ariaLabel={Util.getLabelValue('householdtooltiptext')}
                                        tooltipIcon="fa fa-info-circle"
                                        labelKey="EmpPaid1000tooltiplbl"></UX>
                                </UX>
                                <UX type="column" className="col-md-6 p-0">
                                    <UX
                                        id="hasEmpPaid"
```

---

## ADA FIX (label) from app/src/Pages/Revenue/AccountMaintenance/ProcessExperienceTransfer/BusinessTransfPredHstDtls/#Index.root.jsx
BEFORE:
```jsx
                                <UX id="ean" type="label" className="kv-label" labelKey="ean"></UX>
                                <UX
                                    selector="#eanpopup"
                                    linkWith="ean"
                                    position="top"
                                    type="tooltip"
                                    createNewOptions={{ interactive: true }}
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="content"></UX>
                            </UX>
                            <UX type="column" className="col-xl-1 col-md-1 col-sm-1">
                                <UX type="label" className="kv-label" labelKey="separator"></UX>
```
AFTER (ADA compliant):
```jsx
                                <UX id="ean" type="label" className="kv-label" labelKey="ean"></UX>
                                <UX
                                    selector="#eanpopup"
                                    linkWith="ean"
                                    position="top"
                                    type="tooltip"
                                    ariaLabel={Util.getLabelValue('tooltiplabel')}
                                    createNewOptions={{ interactive: true }}
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="content"></UX>
                            </UX>
                            <UX type="column" className="col-xl-1 col-md-1 col-sm-1">
                                <UX type="label" className="kv-label" labelKey="separator"></UX>
```

---

## ADA FIX (label) from app/src/Pages/Revenue/AccountMaintenance/ProcessExperienceTransfer/BusinessTransfSuccHstDtls/#Index.root.jsx
BEFORE:
```jsx
                                <UX id="ean" className="kv-label" type="label" labelKey="ean"></UX>
                                <UX
                                    selector="#eanpopup"
                                    linkWith="ean"
                                    position="top"
                                    type="tooltip"
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="content"></UX>
                            </UX>
                            <UX type="column">
                                <UX type="para">
                                    <UX type="section" sectionType="span" labelKey="ean" className="kv-value sr-only">,</UX>
```
AFTER (ADA compliant):
```jsx
                                <UX id="ean" className="kv-label" type="label" labelKey="ean"></UX>
                                <UX
                                    selector="#eanpopup"
                                    linkWith="ean"
                                    position="top"
                                    type="tooltip"
                                    ariaLabel={Util.getLabelValue('tooltiplabel')}
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="content"></UX>
                            </UX>
                            <UX type="column">
                                <UX type="para">
                                    <UX type="section" sectionType="span" labelKey="ean" className="kv-value sr-only">,</UX>
```

---

## ADA FIX (label) from app/src/Pages/ViewAndMaintain/ContactInformation/Summary/#index.root.jsx
BEFORE:
```jsx
                                <UX type="section" className="col-sm-1 p-0 mt-2">
                                    <UX type="label" className="hide" id="emptylbl">
                                        <UX
                                            linkWith="emptylbl"
                                            position="top"
                                            type="tooltip"
                                            tooltipIcon="fa fa-info-circle">
                                            <UX
                                                type="section"
                                                labelKey="electroniccoresspondancetooltip"></UX>
                                        </UX>
                                    </UX>
```
AFTER (ADA compliant):
```jsx
                                <UX type="section" className="col-sm-1 p-0 mt-2">
                                    <UX type="label" className="hide" id="emptylbl">
                                        <UX
                                            linkWith="emptylbl"
                                            position="top"
                                            type="tooltip"
                                            ariaLabel={Util.getLabelValue('electroniccoresspondancelbl') + ' ' + Util.getLabelValue('tooltip')}
                                            tooltipIcon="fa fa-info-circle">
                                            <UX
                                                type="section"
                                                labelKey="electroniccoresspondancetooltip"></UX>
                                        </UX>
                                    </UX>
```

---

## ADA FIX (label) from app/src/Pages/ViewAndMaintain/PaymentSummary/PaymentSummary.jsx
BEFORE:
```jsx
        } else {
            return (
                row.paymentID ?
                    <UX
                        id={`viewReportingUnit_${row.$id}`}
                        type="hyperLink"
                        arialabelledby={`paymentdetailsid_${row.$id}`}
                        className="editduapgm-link-color"
                        click={() => {
                            this.selectedRow(row);
                        }}>
                        <UX
                            className="sr-only"
                            type="label"
                            labelKey="PaymentDetails"
                            id={`paymentdetailsid_${row.$id}`}></UX>

                        {row.paymentID}
                    </UX> : Util.getLabelValue('NotApplicable')
            );
```
AFTER (ADA compliant):
```jsx
        } else {
            return (
                row.paymentID ?
                    <UX
                        id={`viewReportingUnit_${row.$id}`}
                        type="hyperLink"
                        role="button"
                        arialabelledby={`paymentdetailsid_${row.$id}`}
                        className="editduapgm-link-color"
                        click={() => {
                            this.selectedRow(row);
                        }}>
                        <UX
                            className="sr-only"
                            type="label"
                            ariaLabel={Util.getLabelValue('PaymentDetails') + ' ' + appConstants.opensamodal}
                            labelKey="PaymentDetails"
                            id={`paymentdetailsid_${row.$id}`}></UX>

                        {row.paymentID}
                    </UX> : Util.getLabelValue('NotApplicable')
            );
```

---

## ADA FIX (label) from app/src/Pages/Revenue/WOTC/SearchWotc/#Index.root.jsx
BEFORE:
```jsx
                    </UX>
                    <UX
                        type="page"
                        showIf={
                            AppContext.model.getValue('shownoresults')
                        }>
                            <span role="alert" aria-live="polite">
                        <UX
                            id="norecord"
                            type="label"
                            labelKey="norecordSelected"
                            className="pl-0 pl-1 mt-3"></UX> </span>
                    </UX>
                    { }
                </UX>
            </UX>
        </UX>
    );
```
AFTER (ADA compliant):
```jsx
                    </UX>
                    <UX
                        type="page"
                        showIf={
                            AppContext.model.getValue('shownoresults')
                        }>
                        <span role="alert" aria-live="polite">
                            <UX
                                id="norecord"
                                type="label"
                                labelKey="norecordSelected"
                                className="pl-0 pl-1 mt-3"></UX> </span>
                    </UX>
                    { }
                </UX>
            </UX>
        </UX>
    );
```

---

## ADA FIX (label) from tops/src/Pages/Top/Claimant/DebtOffsetCycle/#Index.root.jsx
BEFORE:
```jsx
                            <UX type="column" className="col-md-9 ux-col-xs12 col-sm-12 pl-0 pr-0">
                                <UX type="label" className="kv-label" labelKey="totals"></UX>
                            </UX>
                            <UX type="column" className="col-md-1 ux-col-xs12 col-sm-12 pl-0 pr-0">
                                <UX type="para" className="mt-0">
                                    <UX type="section" sectionType="span" className="kv-value sr-only"
                                        ariaLabel={Util.getLabelValue('totalamt') + formatAmount(AppContext.model.getValue('debtSearchResult.netCollection')) + Util.getLabelValue('toatlfeamt') + formatAmount(AppContext.model.getValue('debtSearchResult.totalFeeAmount'))}></UX>
                                    <span aria-hidden="true">
                                        {(AppContext.model.getValue('debtSearchResult.netCollection') || '').trim()
                                            ?
                                            formatAmount(AppContext.model.getValue('debtSearchResult.netCollection')) : Util.getLabelValue('notavailble')}
                                    </span>
                                </UX>
```
AFTER (ADA compliant):
```jsx
                            <UX type="column" className="col-md-9 ux-col-xs12 col-sm-12 pl-0 pr-0">
                                <UX type="label" className="kv-label" labelKey="totals"></UX>
                            </UX>
                            <UX type="column" className="col-md-1 ux-col-xs12 col-sm-12 pl-0 pr-0">
                                <UX type="para" className="mt-0">
                                    <UX type="section" sectionType="span" className="kv-value sr-only"
                                        ariaLabel={Util.getLabelValue('totalamt') + formatAmount(AppContext.model.getValue('debtSearchResult.netCollection')) + formatAmount(AppContext.model.getValue('debtSearchResult.totalFeeAmount'))}></UX>
                                    <span aria-hidden="true">
                                        {(AppContext.model.getValue('debtSearchResult.netCollection') || '').trim()
                                            ?
                                            formatAmount(AppContext.model.getValue('debtSearchResult.netCollection')) : Util.getLabelValue('notavailble')}
                                    </span>
                                </UX>
```

---

## ADA FIX (label) from app/src/Pages/Benefits/Workshare/AddWorkshareEmployeeFilingMethod/#index.root.jsx
BEFORE:
```jsx
                </UX>
            </UX>
            <UX type="row" className="mt-3"
                showIf={AppContext.model.getValue("errorObjList")?.length > 0}
            >
                <UX type="column" className="w-100">
                    <UX type="label" labelKey="resolveerrorlbl" className="m-0 p-0"></UX>
                    <UX
                        type="header"
                        header-size="2"
                        labelKey="filerrorslbl"></UX>
                    <UX
                        col-data-keys="recordNo,data,errorMsg"
```
AFTER (ADA compliant):
```jsx
                </UX>
            </UX>
            <UX type="row" className="mt-3"
                showIf={AppContext.model.getValue("errorObjList")?.length > 0}
            >
                <UX type="column" className="w-100">
                    <UX type="row">
                        <span
                            style={{ color: 'red', fontWeight: 'bold', marginRight: 3, marginTop: 3 }}
                            aria-label="error" class="fa fa-warning" aria-hidden="true"
                        ></span>
                        <UX
                            id="fieldError"
                            symbol="error"
                            type="fieldError"
                            labelKey="resolveerrorlbl"
                        />
                    </UX>
                    <UX
                        type="header"
                        header-size="2"
                        labelKey="filerrorslbl"></UX>
                    <UX
                        col-data-keys="recordNo,data,errorMsg"
```

---

## ADA FIX (label) from tops/src/Pages/Top/Claimant/DebtOffsetCycle/#Index.root.jsx
BEFORE:
```jsx
                })
        } else {
            history.goBack();
        }
    };

    useEffect(() => {
        if (document.querySelector('title')) {
            document.querySelector('title').innerText = 'TOP Debt Offset Cycle';
        }
    });

    useEffect(() => {
        getTopsDebtStatsByOffsetcycle();
    }, [AppContext.model.getValue('statuscd')]);

```
AFTER (ADA compliant):
```jsx
                })
        } else {
            history.goBack();
        }
    };

    const dataTableComplete = {
        pagination: {
            options: {
                disablePageTitle: true,
                showTotal: true,
                sizePerPageRenderer: sizePerPageRenderer,
                pageButtonRenderer: pageButtonRenderer,
                paginationTotalRenderer: (from, to, size) => (
                    <UX
                        type="label"
                        className="pagination-content"
                        labelKey="datatablePaginationContent"
                        labelSubstituteText={{
                            from: from,
                            to: to,
                            size: size
                        }}
                    >
                    </UX>
                ),
                hideSizePerPage: false,
                hidePageListOnlyOnePage: false,
            },
        },
    };

    useEffect(() => {
        setTimeout(() => {
            if (document.querySelector('#debtSearchResultss')) {
                document.querySelector('#debtSearchResultss').setAttribute('aria-label', Util.getLabelValue('headernew'));
            }
        }, 1050);
    });

    useEffect(() => {
        getTopsDebtStatsByOffsetcycle();
    }, [AppContext.model.getValue('statuscd')]);

```

---

## ADA FIX (label) from app/src/Pages/Benefits/Collections/CancelDebt/CancelSpecificDebt/#index.root.jsx
BEFORE:
```jsx
                    <div className="col-sm-3 d-flex align-items-center">
                        <UX
                            type="label"
                            labelKey="principaldebt"
                            className="kv-label"
                        />
                        <span aria-hidden="true" className="required-right">
                            <UX
                                type="para"
                                labelKey="required"
                                className="text-danger ml-1"
                            />
                        </span>
                    </div>
                    <UX type="section" sectionType="para" className="col-sm-3 text-left  m-auto">
                    <UX
                        type="label"
                        labelKey="principaldebt"
                        className="sr-only"
                    />
                        {formatAmount(
                            AppContext.model.getValue('specificDebtViewModel.opCaseBalAm'),
                        )}
                    </UX>
                    <UX type="column" className="col-sm-3">
                        <UX
```
AFTER (ADA compliant):
```jsx
                    <div className="col-sm-3 d-flex align-items-center">
                        <UX
                            type="label"
                            labelKey="principaldebt"
                            className="kv-label"
                        />
                        <span aria-hidden="true" className="sr-only required-right">
                            <UX
                                type="para"
                                labelKey="required"
                                className="text-danger ml-1"
                            />
                        </span>
                    </div>
                    <UX type="section" sectionType="para" className="col-sm-3 text-left  m-auto">
                        <UX
                            type="label"
                            labelKey="principaldebt"
                            className="sr-only"
                        />
                        {formatAmount(
                            AppContext.model.getValue('specificDebtViewModel.opCaseBalAm'),
                        )}
                    </UX>
                    <UX type="column" className="col-sm-3">
                        <UX
```

---

## ADA COMPLIANT PATTERN (label) from app\src\Pages\ViewAndMaintain\PaymentSummary\PaymentSummary.jsx
```jsx
<UX
                        className="sr-only"
                        type="label"
                        ariaLabel={Util.getLabelValue('PaymentDetails') + ' ' + appConstants.opensamodal}
                        labelKey="PaymentDetails"
                        id={`paymentdetailsid_${row.$id}`}>
```

---

## ADA COMPLIANT PATTERN (label) from app\src\Pages\BAM\QCAuditLog\Index.jsx
```jsx
<UX
                            type="label"
                            className="pagination-content"
                            role="alert"
                            ariaLive="assertive"
                            labelKey="Empty_message"
                        >
```

---

## ADA COMPLIANT PATTERN (label) from app\src\Pages\Appeal\ScheduleStaffCalender\#index.root.jsx
```jsx
<UX
                type="label"
                id={`statuslbl_${checkboxId}`}
                className="ml-1 mb-0 status-cell-label"
                aria-hidden={redundantWithDisabledState ? 'true' : undefined}>
```