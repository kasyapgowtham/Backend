import React from "react";
import { UX } from "lift-react";

export default function TestPage() {
  return (
    <UX type="page">
      <UX type="row">
        <UX id="endDate" type="date" labelKey="endDateLbl" model="form.endDate" required errormessages={{ required: "common_mandatory_validation" }} />
        <UX click="{onDelete}" symbol="far fa-trash-alt" type="button" />
      </UX>
    </UX>
  );
}