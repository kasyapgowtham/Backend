# ADA examples for Lift <UX type="textarea">

---

## ADA FIX (textarea) from app/src/Pages/DUA/InitialQuestions/#index.root.jsx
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

## ADA FIX (textarea) from app/src/Pages/CancelDebt/CancelOrReversalConfirmation/#index.root.jsx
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

## ADA COMPLIANT PATTERN (textarea) from app\src\Pages\PenaltyDetail\#index.root.jsx
```jsx
<UX
                                    columns="2"
                                    control-size="6"
                                    id="noresize"
                                    model="overPaymentPenaltie.note"
                                    type="textarea"
                                    ariaLabelText="pnotes"
                                    required
                                    className="hideCustomLabel m-0 hideRequiredLabel font-size-16"
                                    wrapperClass="hideCustomLabel"
                                    showRemaining={true}
                                    maxLength="3800"
                                    errormessages={{ required: 'notereqmsg' }}>
```

---

## ADA COMPLIANT PATTERN (textarea) from app\src\Pages\ViewAndMaintain\WithdrawClaimRequest\#index.root.jsx
```jsx
<UX
                            arialabel="please explain here"
                            rows="4"
                            type="textarea"
                            wrap="hard"
                            disabled={AppContext.model.getValue('withdrawClaimRequest.withdrawClaimReqRsn.OTHR') === false}
                            model="withdrawClaimRequest.otherRsn"
                            ariaLabelText="write down other details of the Withdraw Claim Request"
                            maxLength="1000"
                        />
```

---

## ADA COMPLIANT PATTERN (textarea) from app\src\Pages\ViewAndMaintain\TRA\AddBreakDetails\#index.root.jsx
```jsx
<UX
                                    type="textarea"
                                    aria-describedby="notes-error"
                                    labelKey="notes"
                                    validationRules={'AllowAlphanumericForName'}
                                    errormessages={{
                                        AllowAlphanumericForName: 'invalidvalidation',
                                    }}
                                    maxLength="3800"
                                    model="breakDetailsViewModel.noteText">
```

---

## ADA COMPLIANT PATTERN (textarea) from app\src\Pages\ViewAndMaintain\TRA\AddExtenuatingDetails\#index.root.jsx
```jsx
<UX
                            id="extenuatingNotesReason"
                            type="textarea"
                            required
                            labelKey="notes"
                            showRemaining
                            maxLength="3800"
                            validationRules={'AllowAlphanumericForName'}
                            aria-describedby="Notes1-error"
                            labelSubstituteText={labelErrors.translate('Notes1')}
                            errormessages={{
                                required: 'common_mandatory_validation',
                                AllowAlphanumericForName: 'invalidvalidation',
                            }}
                            model="extenuatingDetailsViewModel.noteText">
```

---

## ADA COMPLIANT PATTERN (textarea) from app\src\Pages\ViewAndMaintain\TRA\AddSemesterDetails\#index.root.jsx
```jsx
<UX
                                    type="textarea"
                                    labelKey="notes"
                                    required
                                    validationRules={'AllowAlphanumericForName'}
                                    aria-describedby="notes-error"
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                        AllowAlphanumericOnly: 'invalidvalidation',
                                    }}
                                    maxLength="3800"
                                    model="semesterDetailsViewModel.noteText"
                                    labelSubstituteText={labelErrors.translate('notes')}>
```

---

## ADA COMPLIANT PATTERN (textarea) from app\src\Pages\Revenue\Workflow\EmployerDebtorResolutionItem\#Index.root.jsx
```jsx
<UX
                                        type="textarea" id="notes"
                                        className="px-0"
                                        maxLength="3800"
                                        model="EmployerDebtorResolutionitem.Notes"
                                        labelKey="notes" ariaLabelText="Notes"
                                        disabled={
                                            AppContext.model.getValue(
                                                'rowData.StatusCd',
                                            ) === appConstants.closed || secureComp}
                                    >
```

---

## ADA COMPLIANT PATTERN (textarea) from app\src\Pages\Revenue\Workflow\ForeclosureWorkflow\#Index.root.jsx
```jsx
<UX
                                type="textarea" id="notes"
                                maxLength="3800"
                                model="ForeclosureWorkflowScreenDetails.Notes"
                                labelKey="notes" ariaLabelText="Notes"
                                disabled={(AppContext.model.getValue('IsWorkFlowDisabled') === true) || secureComp}
                            >
```

---

## ADA COMPLIANT PATTERN (textarea) from app\src\Pages\Revenue\Workflow\MaintainSecurity\#Index.root.jsx
```jsx
<UX type="textarea"
                                    maxLength="250"
                                    disabled={secureComp}
                                    ariaLabelText="comments"
                                    labelKey="comments"
                                    required
                                    model="UserMaintenance.Comments"
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}
                                    labelSubstituteText={LabelErrors.translate(
                                        'comments',
                                    )}
                                >
```

---

## ADA COMPLIANT PATTERN (textarea) from app\src\Pages\Revenue\Workflow\ProcessNewSecurity\#Index.root.jsx
```jsx
<UX
                                disabled={
                                    AppContext.model.getValue(
                                        'isDisabled'
                                    ) || secureComponent
                                }
                                labelKey="notes"
                                id="rlsnotes" ariaLabelText="notes"
                                model="newSecurityDetailsVM.securityNote.text"
                                type="textarea"
                                maxLength="500">
```

---

## ADA COMPLIANT PATTERN (textarea) from app\src\Pages\Revenue\Workflow\WageAdjustmentException\WageAdjustmentApproveDenial\#Index.root.jsx
```jsx
<UX
                                    model="WageAdjustmentExceptionApproveDenialViewModel.notes"

                                    id="notes"
                                    type="textarea"
                                    wrap="hard"
                                    disabled={
                                        ![
                                            appConstants.GenericOpenlnk,
                                            appConstants.workflowstatus.pending,
                                            appConstants.workflowstatus.inprogress,
                                            appConstants.Pending, appConstants.inprogress
                                        ].includes(
                                            AppContext.model.getValue('rowData.StatusCd')
                                        )
                                        || secureComp
                                    }
// eslint-disable-next-line jsx-a11y/aria-proptypes
                                    aria-required=""
                                    showRemaining
                                    maxLength="250"
                                >
```

---

## ADA COMPLIANT PATTERN (textarea) from app\src\Pages\Revenue\FieldAudit\ConductFieldAudit\ConductAudit\ReclassifiedWages\#Index.root.jsx
```jsx
<UX
                type="textarea"
                maxLength="1000"
                usePrefixStyle="prepend"
                id={`reclassifiedwageslist${indexValue}_explanation`}
                aria-labelledby="laborcategory"
                className="textBoxWidth-datatable"
                disabled={AppContext.model.getValue('isReadOnly')}
                model={`reclassifiedwageslist[${indexValue}].comment`}>
```

---

## ADA COMPLIANT PATTERN (textarea) from app\src\Pages\Revenue\Correspondence\AdjustCorrespondence\#Index.root.jsx
```jsx
<UX
                            type="textarea"
                            wrap="hard"
                            className="hide-errorlabel"
                            ariaLabelText="Reason for Hold"
                            required
                            labelSubstituteText={labelErrors.translate(AppContext.model.getValue('adjustErrlbl'))}
                            errormessages={{
                                required: 'common_mandatory_validation',
                            }}
                            model="reasonForAdjust"
                            maxLength="250">
```

---

## ADA COMPLIANT PATTERN (textarea) from app\src\Pages\Revenue\Correspondence\RegenerateCorrespondence\#Index.root.jsx
```jsx
<UX
                            type="textarea"
                            wrap="hard"
                            className="hide-errorlabel"
                            required
                            ariaLabelText="Notes"
                            labelSubstituteText={LabelErrors.translate(
                                'notes',
                            )}
                            errormessages={{ required: "common_mandatory_validation" }}
                            model="regenerateNotes"
                            maxLength="250">
```

---

## ADA COMPLIANT PATTERN (textarea) from app\src\Pages\Revenue\Collections\ManageLegal\RequestForCreditorExam\#Index.root.jsx
```jsx
<UX type="textarea" ariaLabelText="special conditions" model="creditorExamModel.settlementDetails.specialConditions" maxLength="500">
```

---

## ADA COMPLIANT PATTERN (textarea) from app\src\Pages\Revenue\Collections\ManageLegal\RequestForCreditorExam\#Index.root.jsx
```jsx
<UX type="textarea" ariaLabelText="AG Action requested/ recommended" model="creditorExamModel.actionReq.actionRecommended" maxLength="500">
```

---

## ADA COMPLIANT PATTERN (textarea) from app\src\Pages\Revenue\AccountMaintenance\MaintainSecurity\SecurityDetails\#Index.root.jsx
```jsx
<UX
                                    id="text1"
                                    model="maintainSecurityDetails.securityNote.text"
                                    type="textarea"
                                    labelKey="adetail6"
                                    ariaLabelText="notes"
                                    wrap="hard"
                                    maxLength="500"
                                    disabled={
                                        AppContext.model.getValue('editableField') !== true ||
                                        secureComp
                                    }>
```

---

## ADA COMPLIANT PATTERN (textarea) from app\src\Pages\Revenue\AccountMaintenance\MaintainSecurity\SecurityDetails\#Index.root.jsx
```jsx
<UX
                                    id="text2"
                                    labelKey="adetail6"
                                    model="maintainSecurityDetails.releaseNote.text"
                                    className="hideCustomLabel"
                                    type="textarea"
                                    ariaLabelText="notes"
                                    maxLength="500"
                                    required={isRequired}
                                    disabled={
                                        AppContext.model.getValue('editableField') !== true ||
                                        secureComp
                                    }>
```

---

## ADA COMPLIANT PATTERN (textarea) from app\src\Pages\Revenue\AccountMaintenance\MaintainOrgLiaType\EntityTypeCorrection\#Index.root.jsx
```jsx
<UX
                                    id="text2"
                                    model="EntityTypeDetails.rsnFRChnge"
                                    type="textarea"
                                    ariaLabelText="Enter explanation for Correction"
                                    maxLength="500"
                                    labelSubstituteText={LabelErrors.translate('explanationerr')}
                                    labelKey="explanation"
                                    required
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}>
```

---

## ADA COMPLIANT PATTERN (textarea) from app\src\Pages\CancelDebt\CancelAllDebt\#index.root.jsx
```jsx
<UX
                            columns="2"
                            control-size="6"
                            id="noresize"
                            maxLength="250"
                            model="cancelDebtDtls.comment"
                            required
                            type="textarea"
                            labelKey="comment"
                            ariaLabelText={Util.getLabelValue('comment')}
                            className="hideCustomLabel m-0 hideRequiredLabel"
                            wrapperClass="hideCustomLabel"
                            labelSubstituteText={LabelErrors.translate('comment')}
                            errormessages={{ required: 'common_mandatory_validation' }}>
```

---

## ADA COMPLIANT PATTERN (textarea) from .claude\worktrees\to-column-sorting-72fcb9\app\src\Pages\Revenue\Workflow\ForeclosureWorkflow\#Index.root.jsx
```jsx
<UX
                                type="textarea" id="notes"
                                maxLength="3800"
                                model="ForeclosureWorkflowScreenDetails.Notes"
                                labelKey="notes" ariaLabelText="Notes"
                                disabled={(AppContext.model.getValue('IsWorkFlowDisabled') == true) || secureComp}
                            >
```