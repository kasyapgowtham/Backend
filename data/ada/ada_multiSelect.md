# ADA examples for Lift <UX type="multiSelect">

---

## ADA FIX (multiSelect) from app/src/Pages/Extensions/ExtensionBenefitsInitialQuestions/#index.root.jsx
BEFORE:
```jsx
                                            AppContext.model.getValue(
                                                'extensionBenefitsInitialQuestionsViewModel.outOfStateEmplydIn',
                                            ) === Lift.Application.AppConstants.yes
                                        }>
                                        <UX
                                            id="multiSelect"
                                            className="extension-benefits-multiselect"
                                            model="extensionBenefitsInitialQuestionsViewModel.claimWrkHistoryViewModel.territories"
                                            name="multiSelect"
                                            placeholder={Util.getLabelValue('selectanoption')}
                                            type="multiSelect"
                                            isMulti={true}
                                            isSearchable={true}
```
AFTER (ADA compliant):
```jsx
                                            AppContext.model.getValue(
                                                'extensionBenefitsInitialQuestionsViewModel.outOfStateEmplydIn',
                                            ) === Lift.Application.AppConstants.yes
                                        }>
                                        <UX
                                            id="multiSelect"
                                            className="extension-benefits-multiselect InputariaLabel"
                                            model="extensionBenefitsInitialQuestionsViewModel.claimWrkHistoryViewModel.territories"
                                            name="multiSelect"
                                            placeholder={Util.getLabelValue('selectanoption')}
                                            type="multiSelect"
                                            isMulti={true}
                                            isSearchable={true}
```

---

## ADA FIX (multiSelect) from app/src/Pages/Appeal/CourtRemand/#index.root.jsx
BEFORE:
```jsx
                                        labelKey="usct"
                                        type="radioButton"
                                        change={ToggleBtn}
                                        value="MSCT"
                                    />
                                </UX>
                                <UX type="column" className="pl-0">
                                    <UX
                                        defaultOption="true"
                                        className="hideCustomLabel alignDropdown"
                                        required={AppContext.model.getValue('CORT') === 'MSCT'}
                                        errormessages={{
                                            required:
                                                'remandlevelerrormsg',
                                        }}
                                        model="CORT-MSCT"
                                        list={AppContext.model.getValue('Other')}
                                        optionValue="value"
                                        optionLabel="label"
                                        ariaLabelledBy="remandtypelabelid"
                                        type="multiSelect"
                                        isMulti="false"></UX>
                                </UX>
                            </UX>
                            <UX
                                type="row"
                                showIf={
                                    AppContext.model.getValue('fileAppealViewModel.levelCD') ===
                                    'MSCT'
```
AFTER (ADA compliant):
```jsx
                                        labelKey="usct"
                                        type="radioButton"
                                        change={ToggleBtn}
                                        value="MSCT"
                                    />
                                </UX>
                            </UX>
                            <UX
                                type="row"
                                showIf={
                                    AppContext.model.getValue('fileAppealViewModel.levelCD') ===
                                    'MSCT'
```

---

## ADA COMPLIANT PATTERN (multiSelect) from app\src\Pages\Revenue\WOTC\SearchWotc\#Index.root.jsx
```jsx
<UX
                                id="employersListSel"
                                name="multiSelect"
                                placeholder="Select an Option"
                                ariaLabel="Employers List"
                                type="multiSelect"
                                isMulti={false}
                                isSearchable={true}
                                clearable={true}
                                closeOnSelect={false}
                                defaultMenuIsOpen={true}
                                optionLabel="display"
                                optionValue="code"
                                model="searchWotcModel.wotcEmpr"
                                list={AppContext.model.getValue('employersList')}
                                labelKey="employer">
```

---

## ADA COMPLIANT PATTERN (multiSelect) from app\src\Pages\Revenue\Workflow\MaintainSecurity\#Index.root.jsx
```jsx
<UX
                                    id="assignedUnits"
                                    model="assignedUnits"
                                    name="multiSelect"
                                    placeholder="Select an Option"
                                    type="multiSelect"
                                    ariaLabel="Work Unit"
                                    // disabled={Lift.Application.Security.getProfile().userNumber === AppContext.model.getValue('rowData.Str7') &&
                                    //     (AppContext.model.getValue('rowData.Str6') !== 'N')}
                                    isMulti={true}
                                    isSearchable={true}
                                    disabled={secureComp}
                                    clearable={true}
                                    closeOnSelect={false}
                                    defaultMenuIsOpen={true}
                                    list={AppContext.model.getValue('WKFL_UNIT')}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}
                                    required
                                    labelSubstituteText={LabelErrors.translate(
                                        'workunit',
                                    )}
                                    labelKey="workunit">
```

---

## ADA COMPLIANT PATTERN (multiSelect) from app\src\Pages\Revenue\AccountMaintenance\MaintainUsersAndRoles\SearchMaintainUsersAndRoles\#Index.root.jsx
```jsx
<UX
                                                id="assignRoles"
                                                model="assignedRoles"
                                                name="multiSelect"
                                                placeholder="Select an Option"
                                                ariaLabel="Assign Roles"
                                                type="multiSelect"
                                                disabled={SecureComponent()}
                                                isMulti={true}
                                                isSearchable={true}
                                                clearable={true}
                                                closeOnSelect={false}
                                                defaultMenuIsOpen={true}
                                                list={AppContext.model.getValue('employerRoles')}
                                                labelKey="assignuserroleshdr">
```

---

## ADA COMPLIANT PATTERN (multiSelect) from app\src\Pages\Revenue\AccountMaintenance\MaintainUsersAndRoles\SearchMaintainUsersAndRoles\#Index.root.jsx
```jsx
<UX
                                                id="assignRoles"
                                                model="assignedRoles"
                                                name="multiSelect"
                                                disabled={SecureComponent()}
                                                placeholder="Select an Option"
                                                ariaLabel="Assign Roles"
                                                type="multiSelect"
                                                isMulti={true}
                                                isSearchable={true}
                                                clearable={true}
                                                closeOnSelect={false}
                                                defaultMenuIsOpen={true}
                                                list={AppContext.model.getValue('tpaRoles')}
                                                labelKey="assignuserroleshdr">
```

---

## ADA COMPLIANT PATTERN (multiSelect) from app\src\Pages\Extensions\ExtensionBenefitsInitialQuestions\#index.root.jsx
```jsx
<UX
                                            id="multiSelect"
                                            className="extension-benefits-multiselect InputariaLabel"
                                            model="extensionBenefitsInitialQuestionsViewModel.claimWrkHistoryViewModel.territories"
                                            name="multiSelect"
                                            placeholder={Util.getLabelValue('selectanoption')}
                                            type="multiSelect"
                                            isMulti={true}
                                            isSearchable={true}
                                            clearable={true}
                                            closeOnSelect={false}
                                            defaultMenuIsOpen={true}
                                            optionValue="CODE"
                                            required
                                            ref-table="STATE_PRVNC"
                                            labelKey="outofstatemsg"
                                            labelSubstituteText={labelErrors.translate(
                                                'outofstatemsg',
                                            )}
                                            errormessages={{
                                                required: 'common_mandatory_validation',
                                            }}>
```

---

## ADA COMPLIANT PATTERN (multiSelect) from app\src\Pages\Core\UserMaintenance\#Index.root.jsx
```jsx
<UX
                                                id="assignRoles"
                                                className="assignedRolebox"
                                                model="assignedRoles"
                                                name="multiSelect"
                                                disabled={secureComp}
                                                placeholder='selectanoption'
                                                ariaLabel="Assign Roles"
                                                type="multiSelect"
                                                isMulti={true}
                                                isSearchable={true}
                                                clearable={true}
                                                closeOnSelect={false}
                                                defaultMenuIsOpen={true}
                                                list={AppContext.model.getValue('availableRoles')}
                                                labelKey="assignuserroleshdr">
```

---

## ADA COMPLIANT PATTERN (multiSelect) from .claude\worktrees\to-column-sorting-72fcb9\app\src\Pages\Core\UserMaintenance\#Index.root.jsx
```jsx
<UX
                                                id="assignRoles"
                                                className="assignedRolebox"
                                                model="assignedRoles"
                                                name="multiSelect"
                                                disabled={secureComp}
                                                placeholder="Select an Option"
                                                ariaLabel="Assign Roles"
                                                type="multiSelect"
                                                isMulti={true}
                                                isSearchable={true}
                                                clearable={true}
                                                closeOnSelect={false}
                                                defaultMenuIsOpen={true}
                                                list={AppContext.model.getValue('availableRoles')}
                                                labelKey="assignuserroleshdr">
```