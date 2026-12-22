# ADA examples for Lift <UX type="fieldError">

---

## ADA FIX (fieldError) from app/src/Pages/DUA/InitialQuestions/#index.root.jsx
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

## ADA FIX (fieldError) from app/src/Pages/AddWorkshareEmployeeFilingMethod/#index.root.jsx
BEFORE:
```jsx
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
```
AFTER (ADA compliant):
```jsx
                showIf={AppContext.model.getValue("errorObjList")?.length > 0}
            >
                <UX type="column" className="w-100">
                    <UX type="row">
                        <span
                            style={{ color: 'red', fontWeight: 'bold', marginRight: 3, marginTop: 3 }}
                            aria-label="error" className="fa fa-warning" aria-hidden="true"
                        ></span>
                        <span className='sr-only'>warning</span>
                        <UX
                            className="ux-error-msg"
                            id="fieldError"
                            symbol="warning"
                            type="fieldError"
                            labelKey="resolveerrorlbl"
                        />
                    </UX>
                    <UX
                        type="header"
```

---

## ADA FIX (fieldError) from app/src/Pages/Benefits/Workshare/AddWorkshareEmployeeFilingMethod/#index.root.jsx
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

## ADA FIX (fieldError) from app/src/UXModule/ExperianAutoComplete/ExperianAutoComplete.jsx
BEFORE:
```jsx
                        <UX type="fieldError" symbol="error">
                            {Util.getLabelValue('michigan_state_validation')}
                        </UX>
                    </UX>
                    <p class="sr-only" id="enterAddressManuallyDesc" aria-hidden="true">opens a dialog</p>
                    <UX
                        showIf={invalidSearch || showManuallyEnter || otherCountrySearch}
                        type="hyperLink"
                        role="button"
                        ariaDescribedby="enterAddressManuallyDesc"
                        className="text-decoration-none font-weight-bold ml-0"
                        mode="primary"
                        preIconClass="fas fa-pen pl-1"
                        click={() => {
                            setShowManuallyEnter(true);
                            showAddressModal(true);
                        }}>
```
AFTER (ADA compliant):
```jsx
                        <UX type="fieldError" symbol="error">
                            {Util.getLabelValue('michigan_state_validation')}
                        </UX>
                    </UX>
                    <p class="sr-only" id="enterAddressManuallyDesc" aria-hidden="true">opens a dialog</p>
                    <UX
                        ref={enterManuallyRef}
                        showIf={invalidSearch || showManuallyEnter || otherCountrySearch}
                        type="hyperLink"
                        role="button"
                        tabIndex="0"
                        ariaDescribedby="enterAddressManuallyDesc"
                        className="text-decoration-none font-weight-bold ml-0"
                        onKeyDown={handleEnterManuallyKeyDown}
                        mode="primary"
                        preIconClass="fas fa-pen pl-1"
                        click={() => {
                            setShowManuallyEnter(true);
                            showAddressModal(true);
                        }}>
```

---

## ADA FIX (fieldError) from app/src/UXModule/ExperianAutoComplete/ExperianAutoComplete.jsx
BEFORE:
```jsx
                    </UX>
                    <UX type="section" sectionType="span" showIf={invalidState}>
                        <UX type="fieldError" symbol="error">
                            {Util.getLabelValue('michigan_state_validation')}
                        </UX>
                    </UX>
                    <UX
                        showIf={invalidSearch || showManuallyEnter || otherCountrySearch}
                        type="hyperLink"
                        role="button"
                        className="text-decoration-none font-weight-bold ml-0"
                        mode="primary"
                        preIconClass="fas fa-pen pl-1"
                        click={() => {
                            setShowManuallyEnter(true);
                            showAddressModal(true);
```
AFTER (ADA compliant):
```jsx
                    </UX>
                    <UX type="section" sectionType="span" showIf={invalidState}>
                        <UX type="fieldError" symbol="error">
                            {Util.getLabelValue('michigan_state_validation')}
                        </UX>
                    </UX>
                    <p class="sr-only" id="enterAddressManuallyDesc" aria-hidden="true">opens a dialog</p>
                    <UX
                        showIf={invalidSearch || showManuallyEnter || otherCountrySearch}
                        type="hyperLink"
                        role="button"
                        ariaDescribedby="enterAddressManuallyDesc"
                        className="text-decoration-none font-weight-bold ml-0"
                        mode="primary"
                        preIconClass="fas fa-pen pl-1"
                        click={() => {
                            setShowManuallyEnter(true);
                            showAddressModal(true);
```

---

## ADA COMPLIANT PATTERN (fieldError) from app\src\Pages\Revenue\AccountMaintenance\ProcessExperienceTransfer\BusinessTransfer\#Index.root.jsx
```jsx
<UX
                            className="ux-error-msg"
                            id="fieldError"
                            symbol="error"
                            type="fieldError"
                            showIf={!isSelected}
                            labelKey="businessTransferType" ariaLabelText="businessTransferType"
                        >
```