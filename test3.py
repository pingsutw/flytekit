import typing
from dataclasses import dataclass
from pprint import pprint
from typing import cast

from dataclasses_json import DataClassJsonMixin, dataclass_json
from marshmallow import Schema, fields
from marshmallow_jsonschema import JSONSchema, base

from flytekit.types.file import FlyteFile


class PinCode(fields.String):
    """Field that serializes to a string of numbers and deserializes
    to a list of numbers.
    """

    def _serialize(self, value, attr, obj, **kwargs):
        print("_serialize")
        if value is None:
            return ""
        return "".join(str(d) for d in value)

    def _deserialize(self, value, attr, data, **kwargs):
        print("_deserialize")
        return [int(c) for c in value]


class testfile(PinCode):
    ...
# base.MARSHMALLOW_TO_PY_TYPES_PAIRS.append((FlyteFile, str))


@dataclass_json
@dataclass
class TestFileStruct(object):
    a: PinCode = None
    b: int = None


class UserSchema(Schema):
    name = fields.String()
    email = fields.String()
    pin_code = PinCode()


t = TestFileStruct()


def noop():
    ...


@dataclass_json
@dataclass
class XFile(object):
    path: str
    downloader: typing.Callable = noop
    remote_path: typing.Optional[str] = None
    remote_source: typing.Optional[str] = None


@dataclass_json
@dataclass
class TestInnerFileStruct(object):
    a: FlyteFile
    b: typing.List[FlyteFile]
    c: typing.Dict[str, FlyteFile]


@dataclass_json
@dataclass
class TestFileStruct:
    aaaaa: XFile
    # eeeeee: testfile

# bowie = dict(name="David Bowie", email="pingsutw@gmail.com", pin_code="1234")
# schema = UserSchema()
# pprint(schema.fields)
# data = schema.dump(bowie)
# result = schema.load(data)
# pprint(result)
# pprint(JSONSchema().dump(schema))
#
# pprint(cast(DataClassJsonMixin, t).schema().fields)
# pprint(JSONSchema().dump(cast(DataClassJsonMixin, t).schema()))


b = XFile(path="123")
a = FlyteFile(path="sdfsdf")
print(a.__class__)
print(issubclass(a.__class__, FlyteFile))
print(XFile.schema())
print(dir(XFile.schema()))
print(cast(DataClassJsonMixin, XFile).schema().fields)
# print("hello", cast(DataClassJsonMixin, TestFileStruct).schema().fields['eeeeee'])
# b = cast(DataClassJsonMixin, TestFileStruct).schema()
# print(b.fields["eeeeee"])
# b.fields["eeeeee"] = fields.String
# b.fields["aaaaa"] = fields.String
# print(b.fields["eeeeee"])
# print(b)
# print("hello", cast(DataClassJsonMixin, TestFileStruct).schema().fields['eeeeee'])

print(UserSchema().fields)
print(JSONSchema().dump(cast(DataClassJsonMixin, TestFileStruct).schema()))
