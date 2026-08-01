export default function FormField({label, name, value, onChange, type = "number"}) {
  return (
    <label className="flex flex-col gap-2">
      <span className="font-medium text-slate-700">{label}</span>
      <input
        name={name}
        value={value}
        onChange={onChange}
        type={type}
        className="rounded border border-slate-300 bg-slate-50 px-3 py-2 text-slate-900"
      />
    </label>
  );
}
