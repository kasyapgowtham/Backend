# Lift Framework `<UX>` ADA Quick Reference

Minimal, standalone ADA-compliant patterns for each Lift `<UX>` control. Use ONLY the requested component without adding unrequested tooltips, buttons, or modals.

---

## `<UX type="text">` (Textbox)
```jsx
<UX
    type="text"
    id="exampleText"
    model="viewModel.fieldName"
    labelKey="fieldLabelKey"
    ariaLabelText={Util.getLabelValue('fieldLabelKey')}
    autoComplete={Lift.AppConfig.autocompleteValue || 'no-fill'}
    maxLength="120"
    required
    labelSubstituteText={LabelErrors.translate('fieldLabelKey')}
    errormessages={{ required: 'common_mandatory_validation' }}
/>
```

---

## `<UX type="select">` (Dropdown / Combobox)
```jsx
<UX
    type="select"
    id="exampleSelect"
    model="viewModel.selectedValue"
    labelKey="selectLabelKey"
    list={AppContext.model.getValue('optionList')}
    optionLabel="display"
    optionValue="code"
    defaultOption="true"
    required
    labelSubstituteText={LabelErrors.translate('selectLabelKey')}
    errormessages={{ required: 'common_mandatory_validation' }}
/>
```

---

## `<UX type="textarea">` (Textarea)
```jsx
<UX
    type="textarea"
    id="exampleTextarea"
    model="viewModel.notes"
    labelKey="notesLabelKey"
    ariaLabelText={Util.getLabelValue('notesLabelKey')}
    rows="4"
    wrap="hard"
    maxLength="3800"
    showRemaining={true}
    required
    labelSubstituteText={LabelErrors.translate('notesLabelKey')}
    errormessages={{ required: 'common_mandatory_validation' }}
/>
```

---

## `<UX type="button">` (Button)
```jsx
<UX
    type="button"
    id="exampleButton"
    mode="primary"
    labelKey="submitbtn"
    ariaLabel={Util.getLabelValue('submitbtn')}
    click={() => handleSubmit()}
/>
```

### Icon-only Delete Button
```jsx
<UX
    id={`deleteFileButton_${row.documentId}`}
    type="button"
    symbol="far fa-trash-alt"
    className="icon-primary cursor-pointer deletebutton"
    useAriaTag="true"
    tabIndex="0"
    ariaLabel={`${Util.getLabelValue('delete')} ${row.fileName}`}
    arialabel={`${Util.getLabelValue('delete')} ${row.fileName}`}
    click={() => deleteFile(index)}
/>
```

---

## `<UX type="checkbox">` (Checkbox)
```jsx
<UX
    id={`selectRow_${index}`}
    type="checkbox"
    model={`items[${index}].isSelected`}
    labelKey="selectlabel"
    ariaLabelText={`${Util.getLabelValue('selectlabel')} ${row.name}`}
    className="checkboxtable"
/>
```

---

## `<UX type="checkboxGroup">` (Checkbox Group)
```jsx
<UX
    id="exampleCheckboxGroup"
    type="checkboxGroup"
    role="group"
    labelKey="groupLabelKey"
    ariaLabelText={`${Util.getLabelValue('groupLabelKey')} List of ${items.length} items`}
    vertical-align="true"
>
    {/* <UX type="checkbox" ... /> items */}
</UX>
```

---

## `<UX type="date">` (Date Picker)
```jsx
<UX
    id="exampleDate"
    type="date"
    model="viewModel.dateField"
    labelKey="dateLabelKey"
    monthDropdown
    yearDropdown
    required
    aria-describedby="exampleDate-error"
    labelSubstituteText={LabelErrors.translate('dateLabelKey')}
    errormessages={{ required: 'common_mandatory_validation' }}
/>
```

---

## `<UX type="currency">` (Currency Input)
```jsx
<UX
    id="exampleAmount"
    type="currency"
    model="viewModel.amount"
    labelKey="amountLabelKey"
    ariaLabelText={Util.getLabelValue('amountLabelKey')}
    prefixLabelText="$"
    separator=","
    usePrefixStyle="prepend"
    inputMode="decimal"
    decimals={2}
    fixedDecimalScale={2}
    maxLength="12"
/>
```

---

## `<UX type="ssn">` (SSN Input)
```jsx
<UX
    id="claimantSSN"
    type="ssn"
    model="viewModel.ssn"
    labelKey="ssnlbl"
    mask="true"
    maskIconHidden="fa fa-eye-slash"
    maskIconShow="fa fa-eye"
    maskLabel={{ show: 'show ssn', hide: 'hide ssn' }}
    maxLength="9"
    inputMode="numeric"
    validationRules={'MinLengthValidator:' + 9}
    errormessages={{ MinLengthValidator: 'ValidateSsn' }}
/>
```

---

## `<UX type="dataTable">` (Data Table)
```jsx
<UX
    id="exampleDataTable"
    type="dataTable"
    datacollection="tableData"
    col-data-keys="col1,col2"
    col-header-keys="header1,header2"
    keyfield="$id"
    emptymsg-key="Empty_message"
    ariaLabelText={Util.getLabelValue('tableCaptionKey')}
    dataTableProps={dataTableComplete}
    responsive={true}
/>
```

---

## `<UX type="tooltip">` (Tooltip)
```jsx
<UX
    linkWith="targetFieldId"
    position="top"
    type="tooltip"
    tooltipIcon="fa fa-info-circle"
    labelKey="fieldTooltipKey"
    ariaLabel={`${Util.getLabelValue('fieldLabelKey')} ${Util.getLabelValue('tooltip')} ${Util.getLabelValue('fieldTooltipKey')}`}
/>
```

---

## `<UX type="badge">` (File Upload Badge with Remove Icon)
```jsx
<UX mode="default" type="badge" className="file-upload-badge">
    {selectedFile.name}
    <UX
        id="removeFileIcon"
        type="icon"
        symbol="far fa-times-circle text-danger"
        className="p-0"
        tabIndex="0"
        ariaLabel={`${selectedFile.name} ${rawFileSizeToKB(selectedFile.size)} Remove file`}
        click={() => resetFile()}
    />
</UX>
```

---

## `<UX type="customspinner">` (Spinner with Screen-Reader Live Region)
```jsx
<>
    <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')} />
    <span
        id="statusAnnouncement"
        role="status"
        aria-live="polite"
        aria-atomic="true"
        className="sr-only"
    >
        {AppContext.model.getValue('statusMessage')}
    </span>
</>
```

---

## `<UX type="downloadFile">` (Download File)
```jsx
<UX
    id={`view_${row.$id}`}
    type="downloadFile"
    isLabel
    labelKey={row.docTitleNA}
    ariaLabel={`${row.docTitleNA} ${Util.getLabelValue('openstab')}`}
    fileExtension="pdf"
    isNewPage
    getFileData={(fileTypeCode) => generateCorres(fileTypeCode)}
    fileTypeCode={row}
/>
```

---

## `<UX type="timepicker">` (Time Picker)
```jsx
<UX
    type="timepicker"
    model={`contactusschedulelist[${col}].enableTime`}
    ariaLabel={row.dayOfWeek}
    defaultValue={enableDateobj}
    timeSteps={{ minutes: 1 }}
    required="true"
/>
```

---

## `<UX type="tabbedSection">` & `<UX type="tabPanel">`
```jsx
<UX id="tabbed_section_1" type="tabbedSection">
    <UX tabTitleKey="all" type="tabPanel">
        {/* Panel content */}
    </UX>
    <UX tabTitleKey="notstarted" type="tabPanel">
        {/* Panel content */}
    </UX>
</UX>
```